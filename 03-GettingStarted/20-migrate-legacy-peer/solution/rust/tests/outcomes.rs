//! Tests 6 and 7: keep "unsupported" apart from "failed", and check the
//! output schema, because rmcp doesn't.

use std::time::Duration;

use migrate_legacy_peer::{
    LEGACY, MODERN, StartError, Status, auto, connect, discover, negotiated, spawn_peer,
    try_resources, try_tool,
};
use rmcp::{model::CallToolRequestParams, service::ClientInitializeError};
use serde_json::json;

const LIMIT: Duration = Duration::from_secs(15);
const TOKEN: (&str, &str) = ("WEATHER_TOKEN", "let-me-in");

/// Test 6a: a feature the peer doesn't offer is unsupported, and nothing is sent.
#[tokio::test]
async fn missing_features_are_unsupported_and_never_sent() {
    let (transport, trace) = spawn_peer("legacy_peer.py", &[], &[]);
    let client = connect(transport, auto(), LIMIT).await.expect("Auto falls back");
    assert_eq!(negotiated(&client).as_deref(), Some(LEGACY));

    let resources = try_resources(&client).await;
    assert_eq!(resources.status, Status::Unsupported, "{}", resources.detail);
    let alerts = try_tool(&client, "get_alerts", json!({"region": "WA"})).await;
    assert_eq!(alerts.status, Status::Unsupported, "{}", alerts.detail);
    let forecast = try_tool(&client, "get_forecast", json!({"city": "Seattle"})).await;
    assert_eq!(forecast.status, Status::Ok, "{}", forecast.detail);
    let _ = client.cancel().await;

    let sent = trace.sent_methods();
    assert!(!sent.iter().any(|method| method == "resources/list"), "{sent:?}");
    let calls = trace.sent_with_method("tools/call");
    assert_eq!(calls.len(), 1, "only get_forecast was called: {sent:?}");
    assert_eq!(calls[0]["params"]["name"], "get_forecast");
}

/// Test 6b: an error on a call is a failure, and it doesn't trigger a fallback.
#[tokio::test]
async fn a_call_error_is_a_failure_not_a_downgrade() {
    for mode in [discover(), auto()] {
        let (transport, trace) = spawn_peer("auth_error_peer.py", &[], &[]);
        let client = connect(transport, mode, LIMIT).await.expect("startup needs no token");
        let outcome = try_tool(&client, "get_forecast", json!({"city": "Seattle"})).await;
        assert_eq!(outcome.status, Status::Failed);
        assert!(outcome.detail.contains("-32010"), "{}", outcome.detail);
        assert_eq!(negotiated(&client).as_deref(), Some(MODERN), "still 2026-07-28");
        let _ = client.cancel().await;
        assert_eq!(trace.sent_methods(), ["server/discover", "tools/list", "tools/call"]);
    }
}

/// Test 6c: a peer that refuses `server/discover` with -32010 isn't a modern
/// error rmcp recognizes, so `Auto` tries `initialize`. The strict peer
/// refuses that too, and rmcp reports both errors.
#[tokio::test]
async fn a_guarded_discover_fails_both_modes() {
    let (transport, trace) = spawn_peer("auth_error_peer.py", &["--guard-discover"], &[]);
    let error = connect(transport, discover(), LIMIT).await.expect_err("Discover refuses");
    assert_eq!(error.json_rpc_code(), Some(-32010), "{error}");
    assert_eq!(trace.sent_methods(), ["server/discover"]);

    let (transport, trace) = spawn_peer("auth_error_peer.py", &["--guard-discover"], &[]);
    let error = connect(transport, auto(), LIMIT).await.expect_err("Auto refuses");
    let StartError::Init(ClientInitializeError::LegacyFallbackFailed { discover, fallback }) =
        &error
    else {
        panic!("expected LegacyFallbackFailed, got {error}");
    };
    assert!(
        matches!(discover.as_ref(), ClientInitializeError::JsonRpcError(e) if e.code.0 == -32010),
        "{discover}"
    );
    assert!(
        matches!(fallback.as_ref(), ClientInitializeError::JsonRpcError(e) if e.code.0 == -32022),
        "{fallback}"
    );
    assert_eq!(trace.sent_methods(), ["server/discover", "initialize"]);
}

/// Test 7: output that breaks the schema reaches the caller unchecked from
/// rmcp. The helper's check marks it failed.
#[tokio::test]
async fn output_that_breaks_the_schema_is_a_failure() {
    let peers = [
        ("auth_error_peer.py", discover(), vec![TOKEN], MODERN),
        ("legacy_peer.py", auto(), vec![], LEGACY),
    ];
    for (script, mode, env, version) in peers {
        let (transport, _) = spawn_peer(script, &["--bad-output"], &env);
        let client = connect(transport, mode, LIMIT).await.expect("connects");
        assert_eq!(negotiated(&client).as_deref(), Some(version));

        let params = CallToolRequestParams::new("get_forecast")
            .with_arguments(json!({"city": "Seattle"}).as_object().cloned().unwrap());
        let raw = client.call_tool(params).await.expect("rmcp accepts the bad output");
        assert_eq!(
            raw.structured_content,
            Some(json!({"city": "Seattle", "temperature_c": "warm"})),
            "{script}"
        );

        let outcome = try_tool(&client, "get_forecast", json!({"city": "Seattle"})).await;
        assert_eq!(outcome.status, Status::Failed, "{script}");
        assert!(outcome.detail.contains("temperature_c should be number"), "{}", outcome.detail);
        assert!(outcome.detail.contains("\"conditions\""), "{}", outcome.detail);
        let _ = client.cancel().await;
    }
}
