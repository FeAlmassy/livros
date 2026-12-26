use estatistica::ler_csv;

fn main() {
    // os mesmos p-valores do Python: os 900 primeiros são nulos verdadeiros
    let (_, cols) = ler_csv("dados/cap22_pvalores.csv");
    let p = &cols[0];
    let m = p.len();
    let real = |i: usize| i >= 900;

    // Benjamini-Hochberg: ordene; ache o maior k com p_(k) <= 0.05 k / m
    let mut ordem: Vec<usize> = (0..m).collect();
    ordem.sort_by(|&i, &j| p[i].total_cmp(&p[j]));
    let k = (1..=m).filter(|&k| p[ordem[k - 1]] <= 0.05 * k as f64 / m as f64)
        .max().unwrap_or(0);
    let mut bh = vec![false; m];
    ordem[..k].iter().for_each(|&i| bh[i] = true);

    let regras: [(&str, Vec<bool>); 3] = [
        ("sem correção", p.iter().map(|&v| v < 0.05).collect()),
        ("Bonferroni", p.iter().map(|&v| v < 0.05 / m as f64).collect()),
        ("BH (FDR 5%)", bh),
    ];
    for (nome, rejeita) in regras {
        let vp = (0..m).filter(|&i| rejeita[i] && real(i)).count();
        let fp = (0..m).filter(|&i| rejeita[i] && !real(i)).count();
        println!("{nome}: {vp} reais, {fp} falsos");
        let fdr = fp as f64 / (vp + fp).max(1) as f64;
        println!("  fração de falsas descobertas {fdr:.2}");
    }
}
