section MyConnector;

[DataSource.Kind="MyConnector", Publish="MyConnector.Publish"]
shared MyConnector.Contents = () =>
    let
        source = "Hello from Custom Connector!"
    in
        source;

MyConnector = [
    Authentication = [
        Anonymous = []
    ]
];

MyConnector.Publish = [
    Beta = true,
    Category = "Other",
    ButtonText = { "My Connector", "Connect to My Connector" }
];