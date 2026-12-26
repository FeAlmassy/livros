use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    // enumeração exata: os 36 resultados de dois dados
    let mut tot = 0;
    let mut a = 0;
    for d1 in 1..=6 {
        for d2 in 1..=6 {
            tot += 1;
            if d1 + d2 == 7 {
                a += 1;
            }
        }
    }
    println!("|Ω| = {tot}, |A| = {a}, P(A) = {a}/{tot}");

    // simulação: 100 000 lançamentos dos dois dados
    let mut rng = StdRng::seed_from_u64(6);
    let n = 100_000;
    let sete = (0..n)
        .filter(|_| rng.random_range(1..=6) + rng.random_range(1..=6) == 7)
        .count();
    let p = sete as f64 / n as f64;
    println!("simulado: {p:.4}  (exato {:.4})", 1.0 / 6.0);
}
