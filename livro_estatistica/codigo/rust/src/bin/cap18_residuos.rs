use estatistica::{coluna, ler_csv, minimos_quadrados};

fn dp(v: &[f64]) -> f64 {
    let n = v.len() as f64;
    let m = v.iter().sum::<f64>() / n;
    (v.iter().map(|a| (a - m).powi(2)).sum::<f64>() / n).sqrt()
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let (x, y) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "target"));
    let linhas: Vec<Vec<f64>> = x.iter().map(|&v| vec![1.0, v]).collect();
    let (b, _) = minimos_quadrados(&linhas, y);
    let ajustado: Vec<f64> = x.iter().map(|xi| b[0] + b[1] * xi).collect();
    let res: Vec<f64> = y.iter().zip(&ajustado).map(|(yi, fi)| yi - fi).collect();
    let mut ord = ajustado.clone();
    ord.sort_by(|a, b| a.total_cmp(b));
    let mediana = (ord[220] + ord[221]) / 2.0;
    let (mut baixo, mut cima) = (Vec::new(), Vec::new());
    for (f, r) in ajustado.iter().zip(&res) {
        if *f < mediana { baixo.push(*r) } else { cima.push(*r) }
    }
    println!("dp dos resíduos, metade de baixo: {:.1}", dp(&baixo));
    println!("dp dos resíduos, metade de cima:  {:.1}", dp(&cima));
    let media = res.iter().sum::<f64>() / res.len() as f64;
    println!("média dos resíduos: {media:.2e}");
}
