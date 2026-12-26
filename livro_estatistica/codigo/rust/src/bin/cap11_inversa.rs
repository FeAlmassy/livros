use rand::{Rng, SeedableRng, rngs::StdRng};
use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let mut rng = StdRng::seed_from_u64(20);
    let n = 100_000;
    let u: Vec<f64> = (0..n).map(|_| rng.random()).collect();
    let taxa = 3.0;
    let t: Vec<f64> = u.iter().map(|&v| -(1.0 - v).ln() / taxa).collect();
    let media = t.iter().sum::<f64>() / n as f64;
    let acima = t.iter().filter(|&&v| v > 0.5).count() as f64 / n as f64;
    println!("média {media:.4} (teórica {:.4})", 1.0 / taxa);
    println!("P(T > 0,5) ~ {acima:.4} (teórica {:.4})", (-1.5_f64).exp());

    let normal = Normal::new(0.0, 1.0).unwrap();
    let z: Vec<f64> = u.iter().map(|&v| normal.inverse_cdf(v)).collect();
    let mz = z.iter().sum::<f64>() / n as f64;
    let dz = (z.iter().map(|v| (v - mz).powi(2)).sum::<f64>() / n as f64).sqrt();
    println!("normal pela inversa: média {mz:.4}, dp {dz:.4}");
}
