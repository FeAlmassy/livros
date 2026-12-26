use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let bmi = coluna(&nomes, &cols, "bmi");
    let alvo = coluna(&nomes, &cols, "target");
    let mut ord = alvo.to_vec();
    ord.sort_by(|a, b| a.total_cmp(b));
    let n = ord.len();
    let mediana = (ord[n / 2 - 1] + ord[n / 2]) / 2.0;

    // tab[obeso][alta]
    let mut tab = [[0usize; 2]; 2];
    for (b, t) in bmi.iter().zip(alvo) {
        tab[(*b >= 30.0) as usize][(*t > mediana) as usize] += 1;
    }
    for (i, rotulo) in ["IMC < 30 ", "IMC >= 30"].iter().enumerate() {
        let tot = tab[i][0] + tab[i][1];
        let p = tab[i][1] as f64 / tot as f64;
        println!("{rotulo}: baixa {:3}, alta {:3}, fração alta {p:.3}",
                 tab[i][0], tab[i][1]);
    }
}
