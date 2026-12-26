use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let bmi = coluna(&nomes, &cols, "bmi");
    let alvo = coluna(&nomes, &cols, "target");
    let sexo = coluna(&nomes, &cols, "sex");
    let mut ord = alvo.to_vec();
    ord.sort_by(|a, b| a.total_cmp(b));
    let n = ord.len();
    let med = (ord[n / 2 - 1] + ord[n / 2]) / 2.0;

    let obeso: Vec<bool> = bmi.iter().map(|&b| b >= 30.0).collect();
    let conta = |f: &dyn Fn(usize) -> bool| (0..n).filter(|&i| f(i)).count();
    let p_obeso = conta(&|i| obeso[i]) as f64 / n as f64;
    let p_ambos = conta(&|i| obeso[i] && alvo[i] > med) as f64 / n as f64;
    println!("P(obeso) = {p_obeso:.3}, P(obeso e alta) = {p_ambos:.3}");
    println!("P(alta | obeso) = {:.3}", p_ambos / p_obeso);

    for s in [1.0, 2.0] {
        let ns = conta(&|i| sexo[i] == s);
        let ob = conta(&|i| sexo[i] == s && obeso[i]);
        println!("P(obeso | sexo {s}) = {:.3}", ob as f64 / ns as f64);
    }
}
