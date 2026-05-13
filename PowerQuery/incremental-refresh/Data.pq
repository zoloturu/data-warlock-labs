let
    Source = Value.NativeQuery(SapHana.Database(SAPHanaServer, [Implementation="2.0", ConnectionTimeout=#duration(0, 1, 0, 0), CommandTimeout=#duration(0, 4, 0, 0)]), SQLQuery_Data, null, [EnableFolding=true]),
    #"Filtered Rows" = Table.SelectRows(Source, each [Date] >= RangeStart and [Date] < RangeEnd)
in
    #"Filtered Rows"