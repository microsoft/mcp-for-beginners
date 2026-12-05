//! Test 5: Streamable HTTP. A 401 or 403 on `server/discover` is an
//! authorization problem, not a sign of a legacy server, so neither mode falls
//! back. An empty 400 is a legacy sign, so only `Auto` falls back.

use std::time::Duration;

use migrate_legacy_peer::{
    LEGACY, Recording, StartError, Trace, auto, connect, discover, negotiated, refuse_downgrade,
    start_http_peer,
};
use rmcp::{
    RoleClient,
    service::ClientLifecycleMode,
    transport::{StreamableHttpClientTransport, Transport},
};

const LIMIT: Duration = Duration::from_secs(15);

fn http_transport(url: &str) -> (impl Transport<RoleClient> + 'static, Trace) {
    let trace = Trace::default();
    let transport = StreamableHttpClientTransport::from_uri(url.to_owned());
    (Recording::new(transport, trace.clone()), trace)
}

async fn refused_for_authorization(status: u16, mode: ClientLifecycleMode, challenge: &str) {
    let peer = start_http_peer(status).await;
    let (transport, trace) = http_transport(&peer.url);
    let error = connect(transport, mode, LIMIT).await.expect_err("no client");
    let StartError::Init(error) = &error else { panic!("{status}: {error}") };
    // rmcp marks only a 401 as "authorization required". A 403 is an
    // insufficient scope. Both carry the WWW-Authenticate challenge.
    assert_eq!(error.is_authorization_required(), status == 401, "{status}: {error}");
    let header = error.auth_challenge().expect("the WWW-Authenticate value");
    assert!(header.contains(challenge), "{status}: {header}");
    assert_eq!(trace.sent_methods(), ["server/discover"], "{status}: no initialize");
}

#[tokio::test]
async fn http_401_and_403_stop_both_modes_without_a_fallback() {
    tokio::join!(
        refused_for_authorization(401, discover(), "resource_metadata="),
        refused_for_authorization(401, auto(), "resource_metadata="),
        refused_for_authorization(403, discover(), "insufficient_scope"),
        refused_for_authorization(403, auto(), "insufficient_scope"),
    );
}

#[tokio::test]
async fn http_empty_400_fails_discover_and_lets_auto_fall_back() {
    let peer = start_http_peer(400).await;

    let (transport, trace) = http_transport(&peer.url);
    let error = connect(transport, discover(), LIMIT).await.expect_err("Discover refuses");
    assert_eq!(error.json_rpc_code(), Some(-32600), "{error}");
    assert_eq!(trace.sent_methods(), ["server/discover"]);

    let (transport, trace) = http_transport(&peer.url);
    let client = connect(transport, auto(), LIMIT).await.expect("Auto falls back");
    assert_eq!(negotiated(&client).as_deref(), Some(LEGACY));
    assert!(refuse_downgrade(&client).is_err());
    let _ = client.cancel().await;
    assert_eq!(
        trace.sent_methods(),
        ["server/discover", "initialize", "notifications/initialized"]
    );
}
