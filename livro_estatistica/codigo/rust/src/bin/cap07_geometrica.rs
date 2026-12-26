use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    let p: f64 = 0.2;
    // P(X = k) = (1-p)^(k-1) p: k-1 fracassos e depois um sucesso
    let pmf = |k: i32| (1.0 - p).powi(k - 1) * p;
    println!("P(X = 1) = {:.3}, P(X = 5) = {:.4}", pmf(1), pmf(5));
    println!("P(X > 10) = {:.4}", (1.0 - p).powi(10));
    println!("média {:.1}, variância {:.1}", 1.0 / p, (1.0 - p) / (p * p));

    let mut rng = StdRng::seed_from_u64(11);
    let n = 100_000;
    let mut soma = 0u64;
    for _ in 0..n {
        let mut k = 1;
        while !rng.random_bool(p) {
            k += 1; // fracassou: tenta de novo
        }
        soma += k;
    }
    println!("simulado: média {:.3}", soma as f64 / n as f64);
}
