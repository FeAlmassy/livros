fn main() {
    // (tratamento, pedra, sucessos, pacientes)
    let d = [
        ("A", "pequena", 81, 87), ("A", "grande", 192, 263),
        ("B", "pequena", 234, 270), ("B", "grande", 55, 80),
    ];
    for (t, p, s, n) in d {
        println!("{t}, pedra {p:<7}: {:.3}", s as f64 / n as f64);
    }
    for t in ["A", "B"] {
        let (s, n) = d.iter().filter(|r| r.0 == t)
            .fold((0, 0), |(s, n), r| (s + r.2, n + r.3));
        println!("{t}, total        : {:.3}", s as f64 / n as f64);
    }
}
