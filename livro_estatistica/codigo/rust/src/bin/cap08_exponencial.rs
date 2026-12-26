use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Exp as ExpSorteio};
use statrs::distribution::{ContinuousCDF, Exp};
use statrs::statistics::{Distribution as _, Median};

fn main() {
    let t = Exp::new(3.0).unwrap(); // statrs usa a taxa
    let m = t.mean().unwrap();
    println!("média {m:.4} h = {:.0} min", 60.0 * m);
    println!("P(T > 30 min) = {:.4}", t.sf(0.5));
    println!("mediana {:.1} min", 60.0 * t.median());
    println!("P(T > 1,5 | T > 1) = {:.4}", t.sf(1.5) / t.sf(1.0));

    // a statrs usa outra versão do rand; para sortear, usamos a rand_distr
    let mut rng = StdRng::seed_from_u64(13);
    let sorteio = ExpSorteio::new(3.0).unwrap();
    let n = 100_000;
    let v: Vec<f64> = (0..n).map(|_| sorteio.sample(&mut rng)).collect();
    let media = v.iter().sum::<f64>() / n as f64;
    let acima = v.iter().filter(|&&x| x > 0.5).count() as f64 / n as f64;
    println!("simulado: média {:.2} min, P(T > 30 min) {acima:.4}",
             60.0 * media);
}
