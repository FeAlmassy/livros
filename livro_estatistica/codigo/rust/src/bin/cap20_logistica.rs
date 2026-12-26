use estatistica::{coluna, ler_csv, resolver};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let t = coluna(&nomes, &cols, "target");
    let mut ord = t.to_vec();
    ord.sort_by(|a, b| a.total_cmp(b));
    let mediana = (ord[220] + ord[221]) / 2.0;
    let y: Vec<f64> = t.iter().map(|v| (*v > mediana) as u8 as f64).collect();
    let (bmi, bp) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "bp"));
    let x: Vec<[f64; 3]> = (0..y.len()).map(|i| [1.0, bmi[i], bp[i]]).collect();

    // Newton-Raphson: b <- b + (Xᵀ W X)⁻¹ Xᵀ (y - p), com W = p(1 - p)
    let mut b = vec![0.0; 3];
    let mut info = vec![vec![0.0; 3]; 3];
    for _ in 0..25 {
        let mut grad = vec![0.0; 3];
        info = vec![vec![0.0; 3]; 3];
        for (xi, yi) in x.iter().zip(&y) {
            let eta: f64 = xi.iter().zip(&b).map(|(a, c)| a * c).sum();
            let p = 1.0 / (1.0 + (-eta).exp());
            for j in 0..3 {
                grad[j] += xi[j] * (yi - p);
                for k in 0..3 {
                    info[j][k] += xi[j] * xi[k] * p * (1.0 - p);
                }
            }
        }
        let passo = resolver(info.clone(), grad);
        b.iter_mut().zip(&passo).for_each(|(bj, d)| *bj += d);
    }
    // erros padrão: raiz da diagonal da inversa da informação (capítulo 13)
    for (j, nome) in ["Intercept", "bmi", "bp"].iter().enumerate() {
        let ej: Vec<f64> = (0..3).map(|k| (k == j) as u8 as f64).collect();
        let ep = resolver(info.clone(), ej)[j].sqrt();
        println!("{nome:>9}: {:8.4} (ep {ep:.4})", b[j]);
    }
    println!("razões de chance: bmi {:.3}, bp {:.3}", b[1].exp(), b[2].exp());
}
