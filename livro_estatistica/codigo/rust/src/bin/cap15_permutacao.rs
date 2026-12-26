use estatistica::{coluna, ler_csv};
use rand::{SeedableRng, rngs::StdRng, seq::SliceRandom};

fn diferenca(y: &[f64], s: &[f64]) -> f64 {
    let (mut s1, mut n1, mut s2, mut n2) = (0.0, 0.0, 0.0, 0.0);
    for (v, g) in y.iter().zip(s) {
        if *g == 1.0 { s1 += v; n1 += 1.0 } else { s2 += v; n2 += 1.0 }
    }
    s1 / n1 - s2 / n2
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let y = coluna(&nomes, &cols, "target");
    let mut sexo = coluna(&nomes, &cols, "sex").to_vec();
    let obs = diferenca(y, &sexo);
    let mut rng = StdRng::seed_from_u64(29);
    let reps = 20_000;
    let extremos = (0..reps)
        .filter(|_| {
            sexo.shuffle(&mut rng);
            diferenca(y, &sexo).abs() >= obs.abs()
        })
        .count();
    println!("diferença observada: {obs:.2}");
    println!("p-valor de permutação: {:.4}", extremos as f64 / reps as f64);
}
