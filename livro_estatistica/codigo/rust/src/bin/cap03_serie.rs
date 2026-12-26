use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/nilo.csv");
    let ano = coluna(&nomes, &cols, "year");
    let v = coluna(&nomes, &cols, "volume");

    // média móvel de 10 anos: a janela anda um ano por vez
    for i in (9..v.len()).step_by(15) {
        let janela = &v[i - 9..=i];
        let m = janela.iter().sum::<f64>() / 10.0;
        println!("{:.0}: anual {:5.0}, móvel {m:6.1}", ano[i], v[i]);
    }
}
