use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Normal};
use statrs::distribution::{ContinuousCDF, StudentsT};

fn main() {
    let mut rng = StdRng::seed_from_u64(26);
    let (mu, n, reps) = (50.0, 20usize, 100_000);
    let normal = Normal::new(mu, 10.0).unwrap();
    let t = StudentsT::new(0.0, 1.0, (n - 1) as f64).unwrap().inverse_cdf(0.975);
    let (mut com_t, mut com_z) = (0, 0);
    for _ in 0..reps {
        let x: Vec<f64> = (0..n).map(|_| normal.sample(&mut rng)).collect();
        let m = x.iter().sum::<f64>() / n as f64;
        let s2 = x.iter().map(|v| (v - m).powi(2)).sum::<f64>() / (n - 1) as f64;
        let ep = (s2 / n as f64).sqrt();
        com_t += ((m - mu).abs() <= t * ep) as u32;
        com_z += ((m - mu).abs() <= 1.96 * ep) as u32;
    }
    println!("t(0,975; 19) = {t:.4}");
    println!("cobertura com t:    {:.4}", com_t as f64 / reps as f64);
    println!("cobertura com 1,96: {:.4}", com_z as f64 / reps as f64);
}
