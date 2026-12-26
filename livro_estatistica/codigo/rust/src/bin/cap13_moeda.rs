use statrs::distribution::{Binomial, Discrete};

fn main() {
    let (k, n) = (7u64, 10u64);
    let l = |p: f64| Binomial::new(p, n).unwrap().pmf(k);
    // procura numa grade de 0,001 a 0,999
    let melhor = (1..1000)
        .map(|i| i as f64 / 1000.0)
        .max_by(|a, b| l(*a).total_cmp(&l(*b)))
        .unwrap();
    println!("p que maximiza L: {melhor:.3}  (k/n = {})", k as f64 / n as f64);
    for q in [0.5, 0.7, 0.9] {
        println!("L({q}) = {:.4}", l(q));
    }
}
