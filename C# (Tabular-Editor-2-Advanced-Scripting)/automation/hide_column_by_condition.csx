foreach (var column in Selected.Columns)
{
    if (column.Name.ToLower().Contains("id"))
    {
        column.IsHidden = true;
    }
}
