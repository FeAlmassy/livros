use estatistica::{coluna, ler_csv};
use rand::{SeedableRng, rngs::StdRng, seq::index};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let idade = coluna(&nomes, &cols, "age");
    let n = idade.len() as f64;
    let mu: f64 = idade.iter().sum::<f64>() / n;
    println!("média da população: {mu:.2}");

    let mut rng = StdRng::seed_from_u64(1);
    for k in 1..=5 {
        // 30 posições distintas, sorteadas
        let pos = index::sample(&mut rng, idade.len(), 30);
        let soma: f64 = pos.iter().map(|i| idade[i]).sum();
        println!("amostra {k}: média {:.2}", soma / 30.0);
    }
}
