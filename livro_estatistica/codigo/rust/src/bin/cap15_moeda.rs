use statrs::distribution::{Binomial, ContinuousCDF, DiscreteCDF, Normal};

fn main() {
    let (k, n) = (60u64, 100u64);
    let b = Binomial::new(0.5, n).unwrap();
    // bilateral: P(X >= 60) + P(X <= 40), que são iguais pela simetria
    let p_exato = b.sf(k - 1) + b.cdf(n - k);
    println!("p-valor exato: {p_exato:.4}");
    let z = (k as f64 - 50.0) / (n as f64 * 0.25).sqrt();
    let p_normal = 2.0 * Normal::new(0.0, 1.0).unwrap().sf(z.abs());
    println!("z = {z:.2}; p-valor pela normal: {p_normal:.4}");
}
