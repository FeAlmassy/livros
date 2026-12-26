use estatistica::{coluna, ler_csv};

fn pearson(x: &[f64], y: &[f64]) -> f64 {
    let n = x.len() as f64;
    let (mx, my) = (x.iter().sum::<f64>() / n, y.iter().sum::<f64>() / n);
    let sxy: f64 = x.iter().zip(y).map(|(a, b)| (a - mx) * (b - my)).sum();
    let sxx: f64 = x.iter().map(|a| (a - mx).powi(2)).sum();
    let syy: f64 = y.iter().map(|b| (b - my).powi(2)).sum();
    sxy / (sxx * syy).sqrt()
}

/// Posto de cada valor: 1 para o menor, n para o maior (sem empates aqui).
fn postos(v: &[f64]) -> Vec<f64> {
    let mut ordem: Vec<usize> = (0..v.len()).collect();
    ordem.sort_by(|&i, &j| v[i].total_cmp(&v[j]));
    let mut p = vec![0.0; v.len()];
    for (posicao, &i) in ordem.iter().enumerate() {
        p[i] = (posicao + 1) as f64;
    }
    p
}

fn main() {
    // os mesmos 20 pontos, já com o atípico, gravados pelo Python
    let (nomes, cols) = ler_csv("dados/spearman.csv");
    let x = coluna(&nomes, &cols, "x");
    let y = coluna(&nomes, &cols, "y");
    let spearman = pearson(&postos(x), &postos(y));
    println!("com atípico: Pearson {:.3}, Spearman {spearman:.3}", pearson(x, y));
}
