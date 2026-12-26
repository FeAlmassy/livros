use estatistica::{ler_csv, resolver};

/// Ridge com variáveis padronizadas: (ZᵀZ + αI) b = Zᵀ(y - ȳ). Devolve o EQM de CV.
fn cv_ridge(z: &[Vec<f64>], y: &[f64], alfa: f64) -> f64 {
    let (n, p) = (y.len(), z[0].len());
    let mut total = 0.0;
    for d in 0..5 {
        let tr: Vec<usize> = (0..n).filter(|i| i % 5 != d).collect();
        let my = tr.iter().map(|&i| y[i]).sum::<f64>() / tr.len() as f64;
        let mut a = vec![vec![0.0; p]; p];
        let mut b = vec![0.0; p];
        for &i in &tr {
            for j in 0..p {
                b[j] += z[i][j] * (y[i] - my);
                for k in 0..p {
                    a[j][k] += z[i][j] * z[i][k];
                }
            }
        }
        (0..p).for_each(|j| a[j][j] += alfa);
        let coef = resolver(a, b);
        for i in (0..n).filter(|i| i % 5 == d) {
            let prev = my + z[i].iter().zip(&coef).map(|(u, c)| u * c).sum::<f64>();
            total += (y[i] - prev).powi(2);
        }
    }
    total / n as f64
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes_completo.csv");
    let p = nomes.len() - 1;
    let y = &cols[p];
    let n = y.len();
    // padroniza cada coluna (com os dados todos, por simplicidade)
    let z: Vec<Vec<f64>> = (0..n)
        .map(|i| {
            (0..p).map(|j| {
                let m = cols[j].iter().sum::<f64>() / n as f64;
                let sq: f64 = cols[j].iter().map(|v| (v - m).powi(2)).sum();
                let s = (sq / n as f64).sqrt();
                (cols[j][i] - m) / s
            }).collect()
        })
        .collect();
    let (melhor, eqm) = (0..=60)
        .map(|k| 10f64.powf(-3.0 + 0.1 * k as f64))
        .map(|a| (a, cv_ridge(&z, y, a)))
        .fold((0.0, f64::INFINITY), |m, c| if c.1 < m.1 { c } else { m });
    println!("ridge: melhor alfa {melhor:.2}");
    println!("  EQM de CV {eqm:.0}");
    println!("  sem penalidade: {:.0}", cv_ridge(&z, y, 0.0));
}
