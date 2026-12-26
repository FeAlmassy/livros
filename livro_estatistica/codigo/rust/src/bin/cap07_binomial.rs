use rand::{Rng, SeedableRng, rngs::StdRng};
use statrs::distribution::{Binomial, Discrete, DiscreteCDF};
use statrs::statistics::Distribution;

fn main() {
    let x = Binomial::new(0.3, 10).unwrap(); // atenção: (p, n)
    println!("P(X = 3)  = {:.4}", x.pmf(3));
    println!("P(X <= 3) = {:.4}", x.cdf(3));
    println!("P(X > 5)  = {:.4}", x.sf(5));
    let (m, v) = (x.mean().unwrap(), x.variance().unwrap());
    println!("média {m:.2}, variância {v:.2}");

    // simulação direta: contar sucessos em 10 tentativas
    let mut rng = StdRng::seed_from_u64(10);
    let n = 100_000;
    let (mut tres, mut soma) = (0, 0);
    for _ in 0..n {
        let k = (0..10).filter(|_| rng.random_bool(0.3)).count();
        tres += (k == 3) as u32;
        soma += k;
    }
    println!("simulado: P(X = 3) = {:.4}, média {:.3}",
             tres as f64 / n as f64, soma as f64 / n as f64);
}
