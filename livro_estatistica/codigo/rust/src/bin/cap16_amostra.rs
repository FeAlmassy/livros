use statrs::distribution::{ContinuousCDF, Normal};

/// n por grupo para detectar p1 -> p2 (aproximação normal clássica).
fn n_por_grupo(p1: f64, p2: f64, alfa: f64, poder: f64) -> f64 {
    let z = Normal::new(0.0, 1.0).unwrap();
    let (za, zb) = (z.inverse_cdf(1.0 - alfa / 2.0), z.inverse_cdf(poder));
    let pm = (p1 + p2) / 2.0;
    let num = za * (2.0 * pm * (1.0 - pm)).sqrt()
        + zb * (p1 * (1.0 - p1) + p2 * (1.0 - p2)).sqrt();
    (num / (p2 - p1)).powi(2)
}

fn main() {
    for (base, novo) in [(0.10, 0.11), (0.10, 0.105), (0.02, 0.022)] {
        let n = n_por_grupo(base, novo, 0.05, 0.8);
        println!("{:.1}% -> {:.1}%: {n:>8.0} por grupo", 100.0 * base, 100.0 * novo);
    }
}
