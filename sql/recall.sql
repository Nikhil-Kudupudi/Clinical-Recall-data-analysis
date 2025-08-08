CREATE TABLE IF NOT EXISTS RECALL(
    id SERIAL PRIMARY KEY ,
    Date DATE NOT NULL,
    BrandNames VARCHAR(255) ,
    ProductDescription TEXT ,
    ProductType TEXT ,
    recallReason TEXT ,
    CompanyName VARCHAR(255) ,
    TerminatedRecall VARCHAR(255) 

);