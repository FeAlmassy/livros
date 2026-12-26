use estatistica::{coluna, ler_csv};

fn mediana(ordenado: &[f64]) -> f64 {
    let n = ordenado.len();
    if n % 2 == 1 {
        ordenado[n / 2]
    } else {
        (ordenado[n / 2 - 1] + ordenado[n / 2]) / 2.0
    }
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let mut y = coluna(&nomes, &cols, "target").to_vec();
    y.sort_by(|a, b| a.total_cmp(b));
    let n = y.len();

    let media = y.iter().sum::<f64>() / n as f64;
    println!("média:          {media:.2}");
    println!("mediana:        {:.2}", mediana(&y));

    // aparada: tira 10% de cada ponta (44 de 442)
    let k = (0.1 * n as f64) as usize;
    let meio = &y[k..n - k];
    let ap = meio.iter().sum::<f64>() / meio.len() as f64;
    println!("média aparada:  {ap:.2}");
}
