use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Exp};

fn main() {
    let mut rng = StdRng::seed_from_u64(18);
    let exp = Exp::new(1.0).unwrap();
    let reps = 100_000;
    for n in [1, 2, 5, 30] {
        let z: Vec<f64> = (0..reps)
            .map(|_| {
                let m = (0..n).map(|_| exp.sample(&mut rng)).sum::<f64>() / n as f64;
                (m - 1.0) * (n as f64).sqrt() // (média - μ) / (σ/√n)
            })
            .collect();
        // assimetria: média de z³ (z já tem média ~0 e dp ~1)
        let assim = z.iter().map(|v| v.powi(3)).sum::<f64>() / reps as f64;
        let abaixo = z.iter().filter(|&&v| v < 1.96).count() as f64 / reps as f64;
        println!("n = {n:2}: assimetria {assim:.3}, P(Z < 1,96) = {abaixo:.4}");
    }
}
