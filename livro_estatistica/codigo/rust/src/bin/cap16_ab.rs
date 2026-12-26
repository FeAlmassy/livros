use estatistica::{coluna, ler_csv};
use statrs::distribution::{ChiSquared, ContinuousCDF, Normal};

fn main() {
    let (nomes, cols) = ler_csv("dados/ab.csv");
    let (g, c) = (coluna(&nomes, &cols, "grupo"), coluna(&nomes, &cols, "converteu"));
    let (mut n, mut k) = ([0.0; 2], [0.0; 2]);
    for (gi, ci) in g.iter().zip(c) {
        n[*gi as usize] += 1.0;
        k[*gi as usize] += ci;
    }
    let p = [k[0] / n[0], k[1] / n[1]];
    println!("A: {}/{} = {:.4}", k[0], n[0], p[0]);
    println!("B: {}/{} = {:.4}", k[1], n[1], p[1]);

    let meio = (n[0] + n[1]) / 2.0;
    let srm = ((n[0] - meio).powi(2) + (n[1] - meio).powi(2)) / meio;
    println!("SRM: p = {:.3}", ChiSquared::new(1.0).unwrap().sf(srm));

    let pc = (k[0] + k[1]) / (n[0] + n[1]); // proporção combinada, sob H0
    let z = (p[1] - p[0]) / (pc * (1.0 - pc) * (1.0 / n[0] + 1.0 / n[1])).sqrt();
    let normal = Normal::new(0.0, 1.0).unwrap();
    println!("z = {z:.3}, p = {:.4}", 2.0 * normal.sf(z.abs()));
    // intervalo de Wald para a diferença (o statsmodels usa um método melhor)
    let ep = (p[0] * (1.0 - p[0]) / n[0] + p[1] * (1.0 - p[1]) / n[1]).sqrt();
    let d = p[1] - p[0];
    println!("IC 95% de pB - pA: [{:.4}, {:.4}]", d - 1.96 * ep, d + 1.96 * ep);
    println!("lift relativo: {:.1}%", 100.0 * (p[1] / p[0] - 1.0));
}
