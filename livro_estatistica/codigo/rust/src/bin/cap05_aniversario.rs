use rand::{Rng, SeedableRng, rngs::StdRng};

fn p_exata(n: u32) -> f64 {
    let distintos: f64 = (0..n).map(|i| (365 - i) as f64 / 365.0).product();
    1.0 - distintos
}

fn main() {
    let mut rng = StdRng::seed_from_u64(7);
    for n in [10, 23, 50] {
        let turmas = 20_000;
        let mut rep = 0;
        for _ in 0..turmas {
            let mut visto = [false; 365];
            for _ in 0..n {
                let d = rng.random_range(0..365);
                if visto[d] {
                    rep += 1;
                    break; // já houve repetição nesta turma
                }
                visto[d] = true;
            }
        }
        let sim = rep as f64 / turmas as f64;
        println!("n = {n}: exata {:.4}, simulada {sim:.4}", p_exata(n));
    }
}
