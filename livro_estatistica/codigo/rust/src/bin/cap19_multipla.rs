use estatistica::{coluna, ler_csv, minimos_quadrados};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let y = coluna(&nomes, &cols, "target");
    let my = y.iter().sum::<f64>() / y.len() as f64;
    let sqt: f64 = y.iter().map(|v| (v - my).powi(2)).sum();
    let modelos = [vec!["bmi"], vec!["bmi", "bp"], vec!["bmi", "bp", "age", "sex"]];
    for (k, vars) in modelos.iter().enumerate() {
        // matriz X: coluna de 1s e as variáveis (sexo vira 0/1: "sexo é 2")
        let x: Vec<Vec<f64>> = (0..y.len())
            .map(|i| {
                let mut l = vec![1.0];
                for v in vars {
                    let c = coluna(&nomes, &cols, v)[i];
                    l.push(if *v == "sex" { (c == 2.0) as u8 as f64 } else { c });
                }
                l
            })
            .collect();
        let (b, _) = minimos_quadrados(&x, y);
        let mut sqr = 0.0;
        for (l, yi) in x.iter().zip(y) {
            let prev: f64 = l.iter().zip(&b).map(|(a, c)| a * c).sum();
            sqr += (yi - prev).powi(2);
        }
        println!("modelo {}: R² {:.3}", k + 1, 1.0 - sqr / sqt);
        let coefs: Vec<String> = vars.iter().zip(&b[1..])
            .map(|(v, c)| format!("{} {c:.2}", if *v == "sex" { "sexo2" } else { v }))
            .collect();
        println!("  {}", coefs.join(", "));
    }
}
