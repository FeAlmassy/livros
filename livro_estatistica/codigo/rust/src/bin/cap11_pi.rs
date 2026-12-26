use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    let mut rng = StdRng::seed_from_u64(19);
    for n in [100u32, 10_000, 1_000_000] {
        let dentro = (0..n)
            .filter(|_| {
                let (x, y): (f64, f64) = (rng.random(), rng.random());
                x * x + y * y <= 1.0
            })
            .count();
        let p = dentro as f64 / n as f64;
        let ep = (p * (1.0 - p) / n as f64).sqrt();
        println!("n = {n:>9}: pi ~ {:.4}  +- {:.4}", 4.0 * p, 4.0 * 1.96 * ep);
    }
}
