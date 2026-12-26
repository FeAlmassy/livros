use rand::{Rng, SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Normal};

fn log_post(p: f64) -> f64 {
    let (k, n) = (7.0, 10.0);
    if p <= 0.0 || p >= 1.0 {
        return f64::NEG_INFINITY;
    }
    (p * (1.0 - p)).ln() + k * p.ln() + (n - k) * (1.0 - p).ln()
}

fn main() {
    let mut rng = StdRng::seed_from_u64(34);
    let passo = Normal::new(0.0, 0.15).unwrap();
    let mut p = 0.5;
    let mut amostra = Vec::new();
    for i in 0..50_000 {
        let prop = p + passo.sample(&mut rng);
        if rng.random::<f64>().ln() < log_post(prop) - log_post(p) {
            p = prop;
        }
        if i >= 1000 {
            amostra.push(p);
        }
    }
    let m = amostra.iter().sum::<f64>() / amostra.len() as f64;
    amostra.sort_by(|a, b| a.total_cmp(b));
    let q = |f: f64| amostra[(f * amostra.len() as f64) as usize];
    println!("média: MCMC {m:.4}, exata {:.4}", 9.0 / 14.0);
    println!("IC 95%: MCMC [{:.3}, {:.3}]", q(0.025), q(0.975));
}
