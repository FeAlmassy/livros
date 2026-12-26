use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Exp};

fn main() {
    let mut rng = StdRng::seed_from_u64(15);
    let exp = Exp::new(1.0).unwrap();
    let reps = 50_000;
    for n in [1, 4, 16, 64] {
        let medias: Vec<f64> = (0..reps)
            .map(|_| (0..n).map(|_| exp.sample(&mut rng)).sum::<f64>() / n as f64)
            .collect();
        let m = medias.iter().sum::<f64>() / reps as f64;
        let v = medias.iter().map(|x| (x - m).powi(2)).sum::<f64>() / reps as f64;
        println!("n = {n:2}: média das médias {m:.3}, dp {:.3}  (1/√n = {:.3})",
                 v.sqrt(), 1.0 / (n as f64).sqrt());
    }
}
