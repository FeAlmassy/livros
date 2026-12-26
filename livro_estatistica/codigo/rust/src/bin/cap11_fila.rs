use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Exp};

fn espera_media(n: usize, rng: &mut StdRng) -> f64 {
    let chega = Exp::new(1.0 / 2.0).unwrap(); // taxa = 1 / média
    let atende = Exp::new(1.0 / 1.6).unwrap();
    let (mut agora, mut livre, mut total) = (0.0_f64, 0.0_f64, 0.0);
    for _ in 0..n {
        agora += chega.sample(rng);
        let inicio = agora.max(livre);
        total += inicio - agora;
        livre = inicio + atende.sample(rng);
    }
    total / n as f64
}

fn main() {
    let mut rng = StdRng::seed_from_u64(21);
    let dias: Vec<f64> = (0..2000).map(|_| espera_media(200, &mut rng)).collect();
    let k = dias.len() as f64;
    let m = dias.iter().sum::<f64>() / k;
    let s = (dias.iter().map(|d| (d - m).powi(2)).sum::<f64>() / (k - 1.0)).sqrt();
    println!("espera média: {m:.2} min  (erro padrão {:.2})", s / k.sqrt());
    let acima = dias.iter().filter(|&&d| d > 10.0).count() as f64 / k;
    println!("dias com espera média acima de 10 min: {acima:.3}");
}
