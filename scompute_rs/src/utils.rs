pub(crate) fn to_string(s: &str) -> String {
    s.chars()
        .map(|c| {
            if c.is_uppercase() {
                format!(" {}", c.to_lowercase())
            } else {
                c.to_string()
            }
        })
        .collect::<Vec<String>>()
        .join("")
}