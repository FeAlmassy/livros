use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Normal};

fn main() {
    let mut rng = StdRng::seed_from_u64(23);
    let (n, sigma2, reps) = (5, 4.0_f64, 200_000);
    let normal = Normal::new(10.0, sigma2.sqrt()).unwrap();
    let (mut s_n, mut s_n1, mut e_n, mut e_n1) = (0.0, 0.0, 0.0, 0.0);
    for _ in 0..reps {
        let x: Vec<f64> = (0..n).map(|_| normal.sample(&mut rng)).collect();
        let m = x.iter().sum::<f64>() / n as f64;
        let sq: f64 = x.iter().map(|v| (v - m).powi(2)).sum();
        let (a, b) = (sq / n as f64, sq / (n - 1) as f64);
        s_n += a;
        s_n1 += b;
        e_n += (a - sigma2).powi(2);
        e_n1 += (b - sigma2).powi(2);
    }
    let r = reps as f64;
    println!("verdadeira: {sigma2:.1}");
    println!("divisor n:     média {:.3}  (teoria {:.3})", s_n / r, sigma2 * 4.0 / 5.0);
    println!("divisor n - 1: média {:.3}", s_n1 / r);
    println!("EQM com divisor n: {:.3}", e_n / r);
    println!("EQM com divisor n - 1: {:.3}", e_n1 / r);
}
