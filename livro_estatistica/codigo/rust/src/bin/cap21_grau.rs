use estatistica::{ler_csv, minimos_quadrados};

fn potencias(x: f64, g: usize) -> Vec<f64> {
    (0..=g).map(|k| x.powi(k as i32)).collect()
}

fn eqm(x: &[f64], y: &[f64], b: &[f64]) -> f64 {
    let g = b.len() - 1;
    let soma: f64 = x.iter().zip(y)
        .map(|(xi, yi)| {
            let prev: f64 = potencias(*xi, g).iter().zip(b).map(|(p, c)| p * c).sum();
            (yi - prev).powi(2)
        })
        .sum();
    soma / x.len() as f64
}

fn main() {
    let (_, tr) = ler_csv("dados/cap21_treino.csv"); // os mesmos dados do Python
    let (_, te) = ler_csv("dados/cap21_teste.csv");
    for g in [1, 3, 5, 10] {
        let linhas: Vec<Vec<f64>> = tr[0].iter().map(|&x| potencias(x, g)).collect();
        let (b, _) = minimos_quadrados(&linhas, &tr[1]);
        println!("grau {g:2}: EQM treino {:.3}, teste {:.3}",
                 eqm(&tr[0], &tr[1], &b), eqm(&te[0], &te[1], &b));
    }
}
