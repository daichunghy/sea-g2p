use sea_g2p_rs::lang::vi::Normalizer;

#[test]
fn zero_leading_comma_percentages_are_not_grouped_integers() {
    let n = Normalizer::new("vi", None);
    let cases = [
        ("0,020%", "không phẩy không hai không phần trăm"),
        ("0,025%", "không phẩy không hai lăm phần trăm"),
        ("0,005%", "không phẩy không không năm phần trăm"),
        ("-0,005%", "âm không phẩy không không năm phần trăm"),
        ("−0,005%", "âm không phẩy không không năm phần trăm"),
        ("0,000%", "không phẩy không không không phần trăm"),
        ("0,020 %", "không phẩy không hai không phần trăm"),
        ("0,020% và 12%", "không phẩy không hai không phần trăm và mười hai phần trăm"),
    ];
    let failures: Vec<_> = cases
        .into_iter()
        .filter_map(|(input, expected)| {
            let actual = n.normalize(input, false);
            (actual != expected).then_some((input, expected, actual))
        })
        .collect();
    assert!(failures.is_empty(), "{failures:#?}");
}

#[test]
fn leaves_existing_grouping_and_other_contexts_unchanged() {
    let n = Normalizer::new("vi", None);
    for (input, expected) in [
        ("0,02%", "không phẩy không hai phần trăm"),
        ("20%", "hai mươi phần trăm"),
        ("1,50%", "một phẩy năm phần trăm"),
        ("1,234%", "một nghìn hai trăm ba mươi bốn phần trăm"),
        ("1.234%", "một nghìn hai trăm ba mươi bốn phần trăm"),
        ("1,000,000%", "một triệu phần trăm"),
        ("0,020", "không phẩy không hai"),
        ("0,020 kg", "hai mươi ki lô gam"),
        ("10,50 kg", "mười phẩy năm ki lô gam"),
    ] {
        assert_eq!(n.normalize(input, false), expected, "{input:?}");
    }
}
