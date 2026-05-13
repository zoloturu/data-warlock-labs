foreach(var m in Model.AllMeasures)
{
    if(m.Name.ToLower().Contains("score"))
    {
        Output("Table: " + m.Table.Name + ", Measure: " + m.Name);
    }
}