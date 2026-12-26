use statrs::distribution::{Beta, ContinuousCDF};
use statrs::statistics::Distribution;

fn main() {
    let (k, n) = (7.0, 10.0);
    for (a, b) in [(1.0, 1.0), (20.0, 20.0)] {
        let post = Beta::new(a + k, b + n - k).unwrap();
        let (lo, hi) = (post.inverse_cdf(0.025), post.inverse_cdf(0.975));
        let m = post.mean().unwrap();
        println!("priori ({a},{b}): média {m:.3}, IC [{lo:.3}, {hi:.3}]");
    }
}
