//! Which revision does each rmcp lifecycle mode select against an old peer?
//!
//! Each test starts one of the lesson's frozen Python peers, connects with
//! rmcp 3.12.1, and checks both the selected revision and the recorded wire.

use std::time::{Duration, Instant};

use migrate_legacy_peer::{
    Era, LEGACY, MODERN, StartError, Status, auto, auto_unpinned, connect, discover, negotiated,
    prove_revision, refuse_downgrade, require_modern, spawn_peer, try_tool,
};
use rmcp::service::ClientInitializeError;
use serde_json::json;

const LIMIT: Duration = Duration::from_secs(15);
const TOKEN: (&str, &str) = ("WEATHER_TOKEN", "let-me-in");

/// Test 1: a modern peer under `Discover` runs 2026-07-28 end to end.
#[tokio::test]
async fn discover_runs_2026_07_28_against_a_modern_peer() {
    let (transport, trace) = spawn_peer("auth_error_peer.py", &[], &[TOKEN]);
    let client = connect(transport, discover(), LIMIT).await.expect("Discover connects");
    assert_eq!(negotiated(&client).as_deref(), Some(MODERN));
    refuse_downgrade(&client).expect("no downgrade");

    let outcome = try_tool(&client, "get_forecast", json!({"city": "Seattle"})).await;
    assert_eq!(outcome.status, Status::Ok, "{}", outcome.detail);
    assert_eq!(
        outcome.structured,
        Some(json!({"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}))
    );
    let _ = client.cancel().await;

    assert_eq!(trace.sent_methods(), ["server/discover", "tools/list", "tools/call"]);
    let proof = require_modern(&trace.records(), MODERN).expect("the trace proves 2026-07-28");
    assert_eq!(proof.version.as_deref(), Some(MODERN));
}

/// Test 2: `Auto` falls back where `Discover` fails loudly.
#[tokio::test]
async fn auto_falls_back_where_discover_fails_loudly() {
    // Against a modern peer the two modes agree.
    let (transport, trace) = spawn_peer("auth_error_peer.py", &[], &[TOKEN]);
    let client = connect(transport, auto(), LIMIT).await.expect("Auto connects");
    assert_eq!(negotiated(&client).as_deref(), Some(MODERN));
    let _ = client.cancel().await;
    assert_eq!(trace.sent_methods(), ["server/discover"]);

    // Against a legacy peer, any legacy-looking error splits them.
    for (flavor, code) in [
        ("method-not-found", -32601),
        ("invalid-params", -32602),
        ("implementation-defined", -32000),
    ] {
        let (transport, trace) = spawn_peer("legacy_peer.py", &["--discover-error", flavor], &[]);
        let error = connect(transport, discover(), LIMIT).await.expect_err("Discover refuses");
        assert_eq!(error.json_rpc_code(), Some(code), "{flavor}: {error}");
        assert_eq!(trace.sent_methods(), ["server/discover"], "{flavor}: no initialize");

        let (transport, trace) = spawn_peer("legacy_peer.py", &["--discover-error", flavor], &[]);
        let client = connect(transport, auto(), LIMIT).await.expect("Auto falls back");
        assert_eq!(negotiated(&client).as_deref(), Some(LEGACY), "{flavor}");
        assert!(refuse_downgrade(&client).is_err(), "{flavor}: the guard sees the downgrade");
        let _ = client.cancel().await;
        assert_eq!(
            trace.sent_methods(),
            ["server/discover", "initialize", "notifications/initialized"],
            "{flavor}"
        );
        let initialize = &trace.sent_with_method("initialize")[0];
        assert_eq!(initialize["params"]["protocolVersion"], LEGACY, "{flavor}: pinned");
    }

    // A success that isn't a DiscoverResult stops both modes.
    for mode in [discover(), auto()] {
        let (transport, trace) =
            spawn_peer("legacy_peer.py", &["--discover-error", "empty-result"], &[]);
        let error = connect(transport, mode, LIMIT).await.expect_err("no client");
        assert!(
            matches!(error, StartError::Init(ClientInitializeError::ExpectedInitResult(_))),
            "{error}"
        );
        assert_eq!(trace.sent_methods(), ["server/discover"]);
    }
}

/// Without a pinned `legacy_version`, the fallback `initialize` asks for the
/// `ClientConfig` version, 2026-07-28. The legacy peer still answers 2025-11-25.
#[tokio::test]
async fn unpinned_auto_asks_initialize_for_2026_07_28() {
    let (transport, trace) = spawn_peer("legacy_peer.py", &[], &[]);
    let client = connect(transport, auto_unpinned(), LIMIT).await.expect("Auto falls back");
    assert_eq!(negotiated(&client).as_deref(), Some(LEGACY));
    let _ = client.cancel().await;
    let initialize = &trace.sent_with_method("initialize")[0];
    assert_eq!(initialize["params"]["protocolVersion"], MODERN);
}

/// Test 3: the trace guard rejects a legacy trace, even when every call worked.
#[tokio::test]
async fn require_modern_rejects_a_legacy_trace() {
    let (transport, trace) = spawn_peer("legacy_peer.py", &[], &[]);
    let client = connect(transport, auto(), LIMIT).await.expect("Auto falls back");
    let outcome = try_tool(&client, "get_forecast", json!({"city": "Seattle"})).await;
    assert_eq!(outcome.status, Status::Ok, "the old peer still answers: {}", outcome.detail);
    let _ = client.cancel().await;

    let records = trace.records();
    let proof = prove_revision(&records);
    assert_eq!((proof.era, proof.version.as_deref()), (Era::Legacy, Some(LEGACY)));
    let error = require_modern(&records, MODERN).expect_err("the guard rejects the trace");
    assert!(error.to_string().contains("Legacy"), "{error}");

    // A failed Discover leaves nothing to prove either.
    let (transport, trace) = spawn_peer("legacy_peer.py", &[], &[]);
    connect(transport, discover(), LIMIT).await.expect_err("Discover refuses");
    assert_eq!(prove_revision(&trace.records()).era, Era::Unproven);
    assert!(require_modern(&trace.records(), MODERN).is_err());
}

/// Test 4: a silent peer gives a bounded result, never a hang.
#[tokio::test]
async fn silent_peers_are_bounded() {
    let auto_on_silent_legacy = async {
        let (transport, trace) = spawn_peer("legacy_peer.py", &["--discover-error", "silent"], &[]);
        let started = Instant::now();
        let client = connect(transport, auto(), LIMIT).await.expect("Auto falls back");
        let waited = started.elapsed();
        assert_eq!(negotiated(&client).as_deref(), Some(LEGACY));
        assert!(refuse_downgrade(&client).is_err());
        let _ = client.cancel().await;
        assert!(waited >= Duration::from_secs(9), "Auto waited {waited:?}");
        assert_eq!(
            trace.sent_methods(),
            ["server/discover", "initialize", "notifications/initialized"]
        );
    };
    let discover_on_silent_legacy = async {
        let (transport, trace) = spawn_peer("legacy_peer.py", &["--discover-error", "silent"], &[]);
        let limit = Duration::from_secs(3);
        let error = connect(transport, discover(), limit).await.expect_err("no client");
        assert!(matches!(error, StartError::TimedOut(_)), "{error}");
        assert_eq!(trace.sent_methods(), ["server/discover"]);
    };
    let auto_on_dead_peer = async {
        // After Auto falls back, rmcp waits for the initialize reply without
        // a timeout. Only the caller's limit stops it.
        let (transport, trace) = spawn_peer("broken_peer.py", &["--mode", "silent"], &[]);
        let limit = Duration::from_secs(13);
        let error = connect(transport, auto(), limit).await.expect_err("no client");
        assert!(matches!(error, StartError::TimedOut(_)), "{error}");
        assert_eq!(trace.sent_methods(), ["server/discover", "initialize"]);
    };
    tokio::join!(auto_on_silent_legacy, discover_on_silent_legacy, auto_on_dead_peer);
}
