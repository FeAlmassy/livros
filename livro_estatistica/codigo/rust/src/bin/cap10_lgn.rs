use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    let mut rng = StdRng::seed_from_u64(16);
    let mut soma = [0u64; 20]; // 20 sequências de lançamentos
    for n in 1..=5000u64 {
        for s in soma.iter_mut() {
            *s += rng.random_range(1..=6);
        }
        if [10, 100, 1000, 5000].contains(&n) {
            let longe = soma.iter()
                .filter(|&&s| (s as f64 / n as f64 - 3.5).abs() > 0.1)
                .count();
            println!("n = {n:4}: fração a mais de 0,1 de 3,5: {:.2}",
                     longe as f64 / 20.0);
        }
    }
}
