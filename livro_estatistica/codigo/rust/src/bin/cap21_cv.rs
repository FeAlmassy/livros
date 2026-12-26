use estatistica::{ler_csv, minimos_quadrados};

/// EQM de validação cruzada em 5 dobras: o caso i fica na dobra i mod 5.
fn cv(cols: &[Vec<f64>], vars: &[usize], y: &[f64]) -> Vec<f64> {
    let n = y.len();
    let linha = |i: usize| -> Vec<f64> {
        std::iter::once(1.0).chain(vars.iter().map(|&j| cols[j][i])).collect()
    };
    (0..5)
        .map(|d| {
            let treino: Vec<usize> = (0..n).filter(|i| i % 5 != d).collect();
            let x: Vec<Vec<f64>> = treino.iter().map(|&i| linha(i)).collect();
            let yt: Vec<f64> = treino.iter().map(|&i| y[i]).collect();
            let (b, _) = minimos_quadrados(&x, &yt);
            let teste: Vec<usize> = (0..n).filter(|i| i % 5 == d).collect();
            let mut sq = 0.0;
            for &i in &teste {
                let prev: f64 = linha(i).iter().zip(&b).map(|(a, c)| a * c).sum();
                sq += (y[i] - prev).powi(2);
            }
            sq / teste.len() as f64
        })
        .collect()
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes_completo.csv");
    let y = cols[nomes.len() - 1].clone();
    let j = |n: &str| nomes.iter().position(|c| c == n).unwrap();
    let todas: Vec<usize> = (0..nomes.len() - 1).collect();
    let modelos = [("IMC", vec![j("bmi")]),
                   ("IMC + pressão", vec![j("bmi"), j("bp")]),
                   ("todas as 10", todas)];
    for (nome, vars) in modelos {
        let e = cv(&cols, &vars, &y);
        println!("{nome}: EQM médio {:.0}", e.iter().sum::<f64>() / 5.0);
        let r: Vec<String> = e.iter().map(|v| format!("{v:.0}")).collect();
        println!("  por dobra: {}", r.join(" "));
    }
}
