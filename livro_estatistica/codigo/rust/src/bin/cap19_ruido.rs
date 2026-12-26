use estatistica::{coluna, ler_csv, minimos_quadrados};
use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, StandardNormal};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let y = coluna(&nomes, &cols, "target");
    let (bmi, bp) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "bp"));
    let n = y.len();
    let mut rng = StdRng::seed_from_u64(35);
    let ruido: Vec<Vec<f64>> = (0..n)
        .map(|_| (0..100).map(|_| StandardNormal.sample(&mut rng)).collect())
        .collect();
    let my = y.iter().sum::<f64>() / n as f64;
    let sqt: f64 = y.iter().map(|v| (v - my).powi(2)).sum();
    for k in [0, 50, 100] {
        let x: Vec<Vec<f64>> = (0..n)
            .map(|i| [vec![1.0, bmi[i], bp[i]], ruido[i][..k].to_vec()].concat())
            .collect();
        let (b, _) = minimos_quadrados(&x, y);
        let mut sqr = 0.0;
        for (l, yi) in x.iter().zip(y) {
            let prev: f64 = l.iter().zip(&b).map(|(a, c)| a * c).sum();
            sqr += (yi - prev).powi(2);
        }
        let p = (k + 3) as f64; // número de coeficientes
        let r2 = 1.0 - sqr / sqt;
        let r2aj = 1.0 - (sqr / (n as f64 - p)) / (sqt / (n as f64 - 1.0));
        println!("{k:3} variáveis de ruído: R² {r2:.3}, R² ajustado {r2aj:.3}");
    }
}
