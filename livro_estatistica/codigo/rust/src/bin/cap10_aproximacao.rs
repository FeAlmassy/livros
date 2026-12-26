use statrs::distribution::{Binomial, ContinuousCDF, DiscreteCDF, Normal};

fn main() {
    let (n, p) = (100u64, 0.5);
    let x = Binomial::new(p, n).unwrap();
    let (mu, dp) = (n as f64 * p, (n as f64 * p * (1.0 - p)).sqrt());
    let normal = Normal::new(mu, dp).unwrap();
    println!("exata:                  P(X <= 45) = {:.4}", x.cdf(45));
    println!("normal, sem correção:   {:.4}", normal.cdf(45.0));
    println!("normal, com correção:   {:.4}", normal.cdf(45.5));
}
