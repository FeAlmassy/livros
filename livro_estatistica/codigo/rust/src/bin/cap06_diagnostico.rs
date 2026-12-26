use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    let (prev, sens, espec) = (0.01, 0.99, 0.95);

    // fórmula de Bayes
    let p_pos = sens * prev + (1.0 - espec) * (1.0 - prev);
    println!("P(+) = {p_pos:.4}, P(D | +) = {:.4}", sens * prev / p_pos);

    // simulação: um milhão de pessoas
    let mut rng = StdRng::seed_from_u64(8);
    let (mut pos, mut doente_pos) = (0u32, 0u32);
    for _ in 0..1_000_000 {
        let doente = rng.random_bool(prev);
        let p = if doente { sens } else { 1.0 - espec };
        if rng.random_bool(p) {
            pos += 1;
            doente_pos += doente as u32;
        }
    }
    println!("positivos: {pos}, doentes entre eles: {doente_pos}");
    println!("simulado: P(D | +) = {:.4}", doente_pos as f64 / pos as f64);
}
