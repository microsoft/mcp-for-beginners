#[tokio::test]
async fn client_starts_rust_server_and_adds_numbers() {
    let output = tokio::time::timeout(
        std::time::Duration::from_secs(180),
        tokio::process::Command::new(env!("CARGO_BIN_EXE_calculator-client"))
            .kill_on_drop(true)
            .output(),
    )
    .await
    .unwrap()
    .unwrap();
    assert!(
        output.status.success(),
        "{}",
        String::from_utf8_lossy(&output.stderr)
    );
    let stdout = String::from_utf8(output.stdout).unwrap();
    assert!(stdout.contains("2026-07-28"), "{stdout}");
    assert!(stdout.contains("Result: 5"), "{stdout}");
}
