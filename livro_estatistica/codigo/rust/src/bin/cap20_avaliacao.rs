use estatistica::{coluna, ler_csv};

fn main() {
    // os coeficientes do programa anterior (ajustados por Newton-Raphson)
    let b = [-9.9092, 0.2287, 0.0414];
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let t = coluna(&nomes, &cols, "target");
    let mut ord = t.to_vec();
    ord.sort_by(|a, b| a.total_cmp(b));
    let mediana = (ord[220] + ord[221]) / 2.0;
    let (bmi, bp) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "bp"));
    let dados: Vec<(f64, bool)> = (0..t.len())
        .map(|i| {
            let eta = b[0] + b[1] * bmi[i] + b[2] * bp[i];
            (1.0 / (1.0 + (-eta).exp()), t[i] > mediana)
        })
        .collect();
    for corte in [0.5, 0.3] {
        let conta = |prev: bool, real: bool| {
            let casa = |(p, y): &&(f64, bool)| (*p >= corte) == prev && *y == real;
            dados.iter().filter(casa).count() as f64
        };
        let (vp, fp, fn_, vn) = (conta(true, true), conta(true, false),
                                 conta(false, true), conta(false, false));
        println!("corte {corte}: VP {vp}, FP {fp}, FN {fn_}, VN {vn}");
        let acuracia = (vp + vn) / dados.len() as f64;
        println!("  acurácia {acuracia:.3}, precisão {:.3}", vp / (vp + fp));
        println!("  revocação {:.3}", vp / (vp + fn_));
    }
    // AUC = probabilidade de um positivo ter escore maior que um negativo
    let (pos, neg): (Vec<_>, Vec<_>) = dados.iter().partition(|(_, y)| *y);
    let mut vence = 0.0;
    for (pp, _) in &pos {
        for (pn, _) in &neg {
            vence += if pp > pn { 1.0 } else if pp == pn { 0.5 } else { 0.0 };
        }
    }
    println!("AUC = {:.3}", vence / (pos.len() * neg.len()) as f64);
}
