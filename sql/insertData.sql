INSERT INTO RECALL(
    Date,
    BrandNames,
    ProductDescription,
    ProductType,
    recallReason,
    CompanyName,
    TerminatedRecall
) VALUES (
    %s,
    %s,
    %s,
    %s,
    %s,
    %s,
    %s
)