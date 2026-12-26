use statrs::distribution::{Binomial, Discrete, DiscreteCDF, Poisson};

fn main() {
    let b = Binomial::new(0.003, 1000).unwrap();
    let p = Poisson::new(3.0).unwrap();
    for k in 0..7 {
        println!("k = {k}: binomial {:.5}   Poisson {:.5}",
                 b.pmf(k), p.pmf(k));
    }
    println!("P(X >= 8) pela Poisson: {:.4}", p.sf(7));
}
