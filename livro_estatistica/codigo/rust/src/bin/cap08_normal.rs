use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let z = Normal::new(0.0, 1.0).unwrap();
    for k in [1.0, 2.0, 3.0] {
        println!("P(|Z| < {k}) = {:.4}", z.cdf(k) - z.cdf(-k));
    }
    // inverse_cdf é a função quantil (a ppf do scipy)
    println!("z tal que P(Z < z) = 0,975: {:.4}", z.inverse_cdf(0.975));

    let x = Normal::new(170.0, 7.0).unwrap();
    println!("P(X > 185) = {:.4}", x.sf(185.0));
    println!("P(160 < X < 180) = {:.4}", x.cdf(180.0) - x.cdf(160.0));
    println!("percentil 90: {:.1} cm", x.inverse_cdf(0.90));
}
