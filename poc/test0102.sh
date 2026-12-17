/usr/bin/time -v make -C ~/Desktop/TR-migration-C-RUST-/poc/02_bench_c clean release
cargo clean -p bench_rust --manifest-path ~/Desktop/TR-migration-C-RUST-/poc/Cargo.toml
/usr/bin/time -v cargo build -p bench_rust --release --manifest-path ~/Desktop/TR-migration-C-RUST-/poc/Cargo.toml

/usr/bin/time -v /tmp/bench-tr/bench_c_release 50000000
/usr/bin/time -v /tmp/cargo-target-tr/release/bench_rust 50000000
