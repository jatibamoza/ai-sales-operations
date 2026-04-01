export interface Lead {
  Id: string;
  FirstName: string | null;
  LastName: string;
  Company: string;
  Email: string;
  Phone: string | null;
  LeadSource: string;
  Status: string;
  CreatedDate: string;
  Description: string;
  NumberOfEmployees: number | null;
  Industry: string | null;
  Rating: string | null;
  Custom_Notes__c: string;
  OwnerId: string | null;
  Recommended_Listings__c: string | null;
}

export interface Account {
  Id: string;
  Name: string;
  Type: string;
  Industry: string;
  BillingCity: string;
  Phone: string;
  Description: string;
  OwnerId: string;
  Owner_Name__c: string;
}

export interface Opportunity {
  Id: string;
  Name: string;
  AccountId: string;
  StageName: string;
  CloseDate: string;
  Amount: number | null;
  Description: string;
  OwnerId: string;
  Owner_Name__c: string;
  Loss_Reason__c: string | null;
}
