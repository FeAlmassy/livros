use estatistica::{ler_csv, minimos_quadrados};

/// VIF da variável j: 1 / (1 - R²) da regressão de x_j em todas as outras.
fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes_completo.csv");
    let p = nomes.len() - 1; // a última coluna é o alvo
    let n = cols[0].len();
    let mut saida = Vec::new();
    for j in 0..p {
        let xj = &cols[j];
        let outras: Vec<Vec<f64>> = (0..n)
            .map(|i| {
                let mut l = vec![1.0];
                l.extend((0..p).filter(|&k| k != j).map(|k| cols[k][i]));
                l
            })
            .collect();
        let (b, _) = minimos_quadrados(&outras, xj);
        let m = xj.iter().sum::<f64>() / n as f64;
        let (mut sqr, mut sqt) = (0.0, 0.0);
        for (l, v) in outras.iter().zip(xj) {
            let prev: f64 = l.iter().zip(&b).map(|(a, c)| a * c).sum();
            sqr += (v - prev).powi(2);
            sqt += (v - m).powi(2);
        }
        saida.push(format!("{} {:.1}", nomes[j], sqt / sqr)); // 1/(1-R²) = SQT/SQR
    }
    for bloco in saida.chunks(5) {
        println!("VIF: {}", bloco.join(", "));
    }
}
