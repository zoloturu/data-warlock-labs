// Function to clean and standardize text
let
    CleanText = (InputText as nullable text) as nullable text =>
        if InputText = null then null
        else
            let
                Trimmed = Text.Trim(InputText),
                SingleSpaces = Text.Combine(List.Select(Text.Split(Trimmed, " "), each _ <> ""), " "),
                ProperCase = Text.Proper(SingleSpaces)
            in
                ProperCase
in
    CleanText