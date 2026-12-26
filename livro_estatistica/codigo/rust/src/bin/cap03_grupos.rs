use estatistica::{coluna, ler_csv};

fn mediana(v: &mut Vec<f64>) -> f64 {
    v.sort_by(|a, b| a.total_cmp(b));
    let n = v.len();
    if n % 2 == 1 { v[n / 2] } else { (v[n / 2 - 1] + v[n / 2]) / 2.0 }
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let sexo = coluna(&nomes, &cols, "sex");
    let bmi = coluna(&nomes, &cols, "bmi");

    for g in [1.0, 2.0] {
        // separa o IMC de quem é do grupo g
        let mut v: Vec<f64> = bmi.iter().zip(sexo)
            .filter(|(_, s)| **s == g).map(|(b, _)| *b).collect();
        let n = v.len();
        let media = v.iter().sum::<f64>() / n as f64;
        let med = mediana(&mut v);
        println!("sexo {g}: n = {n}, média {media:.2}, mediana {med:.2}");
    }
}
