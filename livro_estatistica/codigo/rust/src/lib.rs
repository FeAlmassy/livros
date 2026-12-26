//! Funções comuns a todos os exemplos do livro.

/// Lê um CSV simples (vírgula, primeira linha = nomes das colunas, valores numéricos).
/// Devolve os nomes e as colunas: colunas[j][i] é o valor da coluna j na linha i.
pub fn ler_csv(caminho: &str) -> (Vec<String>, Vec<Vec<f64>>) {
    let texto = std::fs::read_to_string(caminho).expect("não consegui abrir o CSV");
    let mut linhas = texto.lines();
    let nomes: Vec<String> = linhas.next().unwrap().split(',').map(|s| s.to_string()).collect();
    let mut colunas = vec![Vec::new(); nomes.len()];
    for linha in linhas {
        for (j, campo) in linha.split(',').enumerate() {
            colunas[j].push(campo.parse::<f64>().expect("valor não numérico"));
        }
    }
    (nomes, colunas)
}

/// A coluna com esse nome.
pub fn coluna<'a>(nomes: &[String], colunas: &'a [Vec<f64>], nome: &str) -> &'a [f64] {
    let j = nomes.iter().position(|n| n == nome).expect("coluna não existe");
    &colunas[j]
}

/// Resolve o sistema linear A x = b por eliminação de Gauss com pivoteamento parcial.
pub fn resolver(mut a: Vec<Vec<f64>>, mut b: Vec<f64>) -> Vec<f64> {
    let n = b.len();
    for k in 0..n {
        let p = (k..n).max_by(|&i, &j| a[i][k].abs().total_cmp(&a[j][k].abs())).unwrap();
        a.swap(k, p);
        b.swap(k, p);
        for i in k + 1..n {
            let f = a[i][k] / a[k][k];
            for j in k..n {
                a[i][j] -= f * a[k][j];
            }
            b[i] -= f * b[k];
        }
    }
    let mut x = vec![0.0; n];
    for k in (0..n).rev() {
        let s: f64 = (k + 1..n).map(|j| a[k][j] * x[j]).sum();
        x[k] = (b[k] - s) / a[k][k];
    }
    x
}

/// Mínimos quadrados: as linhas de `x` já incluem a coluna de 1s, se houver intercepto.
/// Devolve os coeficientes e a matriz (XᵀX)⁻¹, usada nos erros padrão.
pub fn minimos_quadrados(x: &[Vec<f64>], y: &[f64]) -> (Vec<f64>, Vec<Vec<f64>>) {
    let p = x[0].len();
    let mut xtx = vec![vec![0.0; p]; p];
    let mut xty = vec![0.0; p];
    for (linha, yi) in x.iter().zip(y) {
        for i in 0..p {
            xty[i] += linha[i] * yi;
            for j in 0..p {
                xtx[i][j] += linha[i] * linha[j];
            }
        }
    }
    let beta = resolver(xtx.clone(), xty);
    // inversa coluna por coluna: resolve (XᵀX) c = e_j
    let colunas: Vec<Vec<f64>> = (0..p)
        .map(|j| resolver(xtx.clone(), (0..p).map(|i| (i == j) as u8 as f64).collect()))
        .collect();
    let inv = (0..p).map(|i| (0..p).map(|j| colunas[j][i]).collect()).collect();
    (beta, inv)
}
