use estatistica::{coluna, ler_csv};
use rand::{SeedableRng, rngs::StdRng, seq::index::sample};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let pop = coluna(&nomes, &cols, "target");
    let big_n = pop.len() as f64;
    let mu = pop.iter().sum::<f64>() / big_n;
    let sigma = (pop.iter().map(|x| (x - mu).powi(2)).sum::<f64>() / big_n).sqrt();
    println!("população: mu = {mu:.2}, sigma = {sigma:.2}");

    let mut rng = StdRng::seed_from_u64(22);
    for n in [10, 40] {
        // amostra sem reposição: n índices distintos
        let medias: Vec<f64> = (0..10_000)
            .map(|_| {
                let idx = sample(&mut rng, pop.len(), n);
                idx.iter().map(|i| pop[i]).sum::<f64>() / n as f64
            })
            .collect();
        let m = medias.iter().sum::<f64>() / 10_000.0;
        let d = (medias.iter().map(|x| (x - m).powi(2)).sum::<f64>() / 10_000.0).sqrt();
        let ep = sigma / (n as f64).sqrt();
        println!("n = {n}: média {m:.2}, dp {d:.2}  (σ/√n = {ep:.2})");
    }
}
