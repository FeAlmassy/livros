use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    let mut rng = StdRng::seed_from_u64(9);
    let n = 100_000;
    let mut ganha_trocando = 0;
    for _ in 0..n {
        let premio = rng.random_range(0..3);
        let escolha = rng.random_range(0..3);
        // o apresentador abre uma porta vazia que não é a escolhida
        let abre = (0..3).find(|&p| p != escolha && p != premio).unwrap();
        // trocar = ir para a porta que sobrou
        let nova = (0..3).find(|&p| p != escolha && p != abre).unwrap();
        if nova == premio {
            ganha_trocando += 1;
        }
    }
    let t = ganha_trocando as f64 / n as f64;
    println!("ficar: {:.4}   trocar: {t:.4}", 1.0 - t);
}
