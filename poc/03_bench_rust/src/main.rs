use std::env;

fn main() {
    // 
    let mut n: usize = 50_000_000;
    if let Some(arg) = env::args().nth(1) {
        if let Ok(val) = arg.parse::<usize>() {
            if val > 0 {
                n = val;
            }
        }
    }
    //

    let mut buf: Vec<u64> = Vec::with_capacity(n);
    for i in 0..n {
        buf.push((i as u64).wrapping_mul(12_345_678_901_234_567_890));
    }

    //
    let mut acc: u64 = 0;
    for (i, &val) in buf.iter().enumerate() {
        acc ^= val.wrapping_add((i as u64) & 0xff);
    }

    println!("acc={acc}");
}
