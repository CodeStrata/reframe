# Data Model

*203 data entities across 12 capabilities.*

| Data Store | Type | Accessed By |
|-----------|------|-------------|
| ACCOUNT-FILE | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| ACCOUNT-INPUT | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport |
| ACCOUNT-OUTPUT | — | BranchMigrationDataExportandImport |
| ACCT-FILE | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport |
| ACCTDAT | — | AccountBalanceandTransactionProcessing, CardAuthorizationDecisionandFraudManagement |
| ACCTFILE-FILE | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport |
| ACCTOUT | — | BranchMigrationDataExportandImport |
| ARRY-FILE | — | AccountBalanceandTransactionProcessing |
| ARRYFILE | — | AccountBalanceandTransactionProcessing |
| AWS.CCDA.CUSTDATA.CLUSTER | Dataset | Unassigned-Programs |
| AWS.CUSTDATA.CLUSTER | VSAM KSDS | Unassigned-Programs |
| AWS.M2.CARDDEMO.ACCTDATA.ARRYPS | Dataset | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.ACCTDATA.IMPORT | Dataset | BranchMigrationDataExportandImport |
| AWS.M2.CARDDEMO.ACCTDATA.PS | Non VSAM | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.ACCTDATA.PSCOMP | Dataset | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.ACCTDATA.VBPS | Dataset | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS | VSAM KSDS | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport, SystemSetupandOperationalUtilities, CardAuthorizationDecisionandFraudManagement |
| AWS.M2.CARDDEMO.CARDDATA.PS | Non VSAM | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX | VSAM AIX | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS | VSAM KSDS | BranchMigrationDataExportandImport, SystemSetupandOperationalUtilities, Unassigned-Programs |
| AWS.M2.CARDDEMO.CARDXREF.IMPORT | Dataset | BranchMigrationDataExportandImport |
| AWS.M2.CARDDEMO.CARDXREF.PS | Non VSAM | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX | VSAM AIX | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH | VSAM PATH | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation, CardAuthorizationDecisionandFraudManagement |
| AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS | VSAM KSDS | AccountBalanceandTransactionProcessing, AccountStatementGeneration, TransactionInquiryReportingandConsolidation, BranchMigrationDataExportandImport, SystemSetupandOperationalUtilities, CardAuthorizationDecisionandFraudManagement, Unassigned-Programs |
| AWS.M2.CARDDEMO.CBL(ZZZZZZZZ) | — | Unassigned-Programs |
| AWS.M2.CARDDEMO.CNTL(DB2CREAT) | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.CNTL(DB2LTCAT) | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.CNTL(DB2LTTYP) | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.CPY | Non VSAM | Unassigned-Programs |
| AWS.M2.CARDDEMO.CUSTDATA.IMPORT | Dataset | BranchMigrationDataExportandImport |
| AWS.M2.CARDDEMO.CUSTDATA.PS | Non VSAM | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS | VSAM KSDS | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport, SystemSetupandOperationalUtilities, CardAuthorizationDecisionandFraudManagement, Unassigned-Programs |
| AWS.M2.CARDDEMO.DALYREJS | GDG Base | AccountBalanceandTransactionProcessing, Unassigned-Programs |
| AWS.M2.CARDDEMO.DALYTRAN.PS | Non VSAM | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.DALYTRAN.PS.INIT | Non VSAM | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.DATEPARM | Non VSAM | TransactionInquiryReportingandConsolidation |
| AWS.M2.CARDDEMO.DBRMLIB | Dataset | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.DCL | Non VSAM | Unassigned-Programs |
| AWS.M2.CARDDEMO.DISCGRP.BKUP | GDG Base | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.DISCGRP.PS | Non VSAM | AccountBalanceandTransactionProcessing, TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS | VSAM KSDS | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.ESDSRRDS.PS | Dataset | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.EXPORT.DATA | VSAM KSDS | BranchMigrationDataExportandImport |
| AWS.M2.CARDDEMO.IMPORT.ERRORS | Dataset | BranchMigrationDataExportandImport |
| AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| AWS.M2.CARDDEMO.JCL(INTRDRJ2) | Non VSAM | SystemSetupandOperationalUtilities |
| AWS.M2.CARDDEMO.LISTCAT | Non VSAM | Unassigned-Programs |
| AWS.M2.CARDDEMO.LISTING(ZZZZZZZZ) | — | Unassigned-Programs |
| AWS.M2.CARDDEMO.LOADLIB | Non VSAM | TransactionTypeReferenceDataMaintenance, PendingAuthorizationDatabaseBackupandRestore, Unassigned-Programs |
| AWS.M2.CARDDEMO.LOADLIB(ZZZZZZZZ) | — | Unassigned-Programs |
| AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| AWS.M2.CARDDEMO.STATEMNT.HTML | Dataset | AccountStatementGeneration |
| AWS.M2.CARDDEMO.STATEMNT.PS | Dataset | AccountStatementGeneration |
| AWS.M2.CARDDEMO.SYSTRAN | GDG Base | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation, Unassigned-Programs |
| AWS.M2.CARDDEMO.TCATBALF.BKUP | GDG Base | TransactionInquiryReportingandConsolidation, Unassigned-Programs |
| AWS.M2.CARDDEMO.TCATBALF.PS | Non VSAM | AccountBalanceandTransactionProcessing |
| AWS.M2.CARDDEMO.TCATBALF.REPT | Non VSAM | TransactionInquiryReportingandConsolidation |
| AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS | VSAM KSDS | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation |
| AWS.M2.CARDDEMO.TRANCATG.PS | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANCATG.PS.BKUP | GDG Base | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANCATG.PS.BKUP(+1) | — | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS | VSAM KSDS | TransactionInquiryReportingandConsolidation, TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANREPT | GDG Base | TransactionInquiryReportingandConsolidation, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.BKUP | GDG Base | TransactionInquiryReportingandConsolidation, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.COMBINED | GDG Base | TransactionInquiryReportingandConsolidation, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.DALY | GDG Base | TransactionInquiryReportingandConsolidation, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.IMPORT | Dataset | BranchMigrationDataExportandImport |
| AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX | VSAM AIX | AccountBalanceandTransactionProcessing, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS | VSAM KSDS | AccountBalanceandTransactionProcessing, AccountStatementGeneration, TransactionInquiryReportingandConsolidation, BranchMigrationDataExportandImport, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANTYPE.BKUP | GDG Base | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANTYPE.BKUP(+1) | — | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANTYPE.PS | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS | VSAM KSDS | TransactionInquiryReportingandConsolidation, TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRXFL.SEQ | Dataset | AccountStatementGeneration |
| AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS | VSAM KSDS | AccountStatementGeneration |
| AWS.M2.CARDDEMO.USRSEC.PS | Non VSAM | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS | VSAM ESDS | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS | VSAM KSDS | UserSecurityProfileManagement, ApplicationMenuandSignon |
| AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS | VSAM RRDS | UserSecurityProfileManagement |
| AWS.M2.CARDEMO.FTP.TEST | Dataset | SystemSetupandOperationalUtilities |
| AWS.M2.CARDEMO.FTP.TEST.BKUP | Dataset | SystemSetupandOperationalUtilities |
| AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR | Dataset | SystemSetupandOperationalUtilities |
| AWS.M2.CICSLOAD(IMSMQPGM) | Dataset | Unassigned-Programs |
| AWS.M2.COBCOPY | Dataset | Unassigned-Programs |
| AWS.M2.COBOL.SRC(IMSMQPGM) | Dataset | Unassigned-Programs |
| AWS.M2.LBD.TXT2PDF.EXEC | Dataset | AccountStatementGeneration |
| C-TR-TYPE-BACKWARD | — | TransactionTypeReferenceDataMaintenance |
| C-TR-TYPE-FORWARD | — | TransactionTypeReferenceDataMaintenance |
| CARD-FILE | — | BranchMigrationDataExportandImport, Unassigned-Programs |
| CARD-INPUT | — | BranchMigrationDataExportandImport, Unassigned-Programs |
| CARD-OUTPUT | — | BranchMigrationDataExportandImport |
| CARDDEMO.AUTHFRDS | DB2 | CardAuthorizationDecisionandFraudManagement |
| CARDDEMO.TRANSACTION_TYPE | DB2 | TransactionTypeReferenceDataMaintenance |
| CARDDEMO.TRANSACTION_TYPE_CATEGORY | DB2 | TransactionTypeReferenceDataMaintenance |
| CARDFILE-FILE | — | BranchMigrationDataExportandImport, Unassigned-Programs |
| CARDOUT | — | BranchMigrationDataExportandImport |
| CCXREF | — | TransactionInquiryReportingandConsolidation, CardAuthorizationDecisionandFraudManagement |
| CEE.SCEELKED | Dataset | Unassigned-Programs |
| CEE.SCEELKEX | Dataset | Unassigned-Programs |
| CEE.SCEEMAC | Dataset | Unassigned-Programs |
| CEE.SCEERUN | — | TransactionTypeReferenceDataMaintenance, Unassigned-Programs |
| CEE.SCEERUN2 | — | Unassigned-Programs |
| CEE.SCEESAMP | Dataset | Unassigned-Programs |
| CICSTS.CICS.SDFHCOB | Dataset | Unassigned-Programs |
| CICSTS.CICS.SDFHLOAD | Missing [Dataset, PDS] | Unassigned-Programs |
| CSF.SCSFMOD0 | Dataset | Unassigned-Programs |
| CUST-FILE | — | AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| CUSTDAT | — | AccountBalanceandTransactionProcessing, CardAuthorizationDecisionandFraudManagement |
| CUSTFILE-FILE | — | AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| CUSTOMER-FILE | — | AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| CUSTOMER-INPUT | — | AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| CUSTOMER-OUTPUT | — | BranchMigrationDataExportandImport |
| CUSTOUT | — | BranchMigrationDataExportandImport |
| CXACAIX | — | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation, CardAuthorizationDecisionandFraudManagement |
| DALYREJS-FILE | — | AccountBalanceandTransactionProcessing |
| DALYTRAN | — | AccountBalanceandTransactionProcessing, Unassigned-Programs |
| DALYTRAN-FILE | — | AccountBalanceandTransactionProcessing, Unassigned-Programs |
| DATE-PARMS-FILE | — | TransactionInquiryReportingandConsolidation |
| DATEPARM | — | TransactionInquiryReportingandConsolidation |
| DBPAUTP0/PAUTDTL1 | — | CardAuthorizationDecisionandFraudManagement, PendingAuthorizationDatabaseBackupandRestore |
| DBPAUTP0/PAUTSUM0 | — | CardAuthorizationDecisionandFraudManagement, PendingAuthorizationDatabaseBackupandRestore |
| DBRMLIB | — | Unassigned-Programs |
| DISCGRP-FILE | — | AccountBalanceandTransactionProcessing |
| ERROR-OUTPUT | — | BranchMigrationDataExportandImport |
| ERROUT | — | BranchMigrationDataExportandImport |
| EXPFILE | — | BranchMigrationDataExportandImport |
| EXPORT-INPUT | — | BranchMigrationDataExportandImport |
| EXPORT-OUTPUT | — | BranchMigrationDataExportandImport |
| GDDM.SADMMOD | Dataset | Unassigned-Programs |
| HTML-FILE | — | AccountStatementGeneration |
| HTMLFILE | — | AccountStatementGeneration |
| IMS.DBDLIB | Dataset | CardAuthorizationDecisionandFraudManagement |
| IMS.PROCLIB | Dataset | CardAuthorizationDecisionandFraudManagement |
| IMS.PSBLIB | Dataset | CardAuthorizationDecisionandFraudManagement |
| IMS.SDFSRESL | Dataset | CardAuthorizationDecisionandFraudManagement, Unassigned-Programs |
| INFILE1 | — | PendingAuthorizationDatabaseBackupandRestore |
| INFILE2 | — | PendingAuthorizationDatabaseBackupandRestore |
| INPFILE | Dataset | TransactionTypeReferenceDataMaintenance |
| ISP.SISPLOAD | Dataset | Unassigned-Programs |
| MQ.SCSQCOBC | Dataset | Unassigned-Programs |
| MQ.SCSQLOAD | Dataset | Unassigned-Programs |
| OEM.CICSTS.DFHCSD | Dataset | SystemSetupandOperationalUtilities |
| OEM.CICSTS.V05R06M0.CICS.SDFHCOB | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHCOB(DFHEILIC) | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHLOAD | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHMAC | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHSAMP(DFHEILID) | Dataset | Unassigned-Programs |
| OEM.DB2.DAZ1.SDSNLOAD | Dataset | TransactionTypeReferenceDataMaintenance, Unassigned-Programs |
| OEM.IMS.IMSP.DBDLIB | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEM.IMS.IMSP.PAUTHDB | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEM.IMS.IMSP.PAUTHDBX | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEM.IMS.IMSP.PSBLIB | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEM.IMS.IMSP.RECON1 | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEM.IMS.IMSP.RECON2 | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEM.IMS.IMSP.RECON3 | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OEMA.DB2.VERSIONA.SDSNLOAD | Dataset | TransactionTypeReferenceDataMaintenance |
| OEMA.IMS.IMSP.SDFSRESL | Missing [Dataset, PDS] | PendingAuthorizationDatabaseBackupandRestore |
| OEMA.IMS.IMSP.SDFSRESL.V151 | — | PendingAuthorizationDatabaseBackupandRestore |
| OEMPP.IMS.V15R01MB.PROCLIB(DFSVSMDB) | Dataset | PendingAuthorizationDatabaseBackupandRestore |
| OPFILE1 | — | PendingAuthorizationDatabaseBackupandRestore |
| OPFILE2 | — | PendingAuthorizationDatabaseBackupandRestore |
| OUT-FILE | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration |
| OUTFIL1 | — | PendingAuthorizationDatabaseBackupandRestore |
| OUTFIL2 | — | PendingAuthorizationDatabaseBackupandRestore |
| OUTFILE | — | AccountBalanceandTransactionProcessing |
| REPORT-FILE | — | TransactionInquiryReportingandConsolidation |
| STMT-FILE | — | AccountStatementGeneration |
| STMTFILE | — | AccountStatementGeneration |
| SYS1.LINKLIB | Dataset | Unassigned-Programs |
| SYS1.MACLIB | Dataset | Unassigned-Programs |
| SYSCIN | — | Unassigned-Programs |
| SYSIBM.SYSDUMMY1 | — | TransactionTypeReferenceDataMaintenance |
| SYSIN | — | Unassigned-Programs |
| SYSLIN | — | Unassigned-Programs |
| SYSLMOD | — | Unassigned-Programs |
| SYSPRINT | — | Unassigned-Programs |
| SYSPUNCH | — | Unassigned-Programs |
| SYSUT1 | — | Unassigned-Programs |
| SYSUT2 | — | Unassigned-Programs |
| TCATBAL-FILE | — | AccountBalanceandTransactionProcessing |
| TR-RECORD | — | TransactionTypeReferenceDataMaintenance |
| TRANCATG-FILE | — | TransactionInquiryReportingandConsolidation, TransactionTypeReferenceDataMaintenance |
| TRANSACT | — | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation, BranchMigrationDataExportandImport |
| TRANSACT-FILE | — | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation, BranchMigrationDataExportandImport, Unassigned-Programs |
| TRANSACTION-INPUT | — | AccountBalanceandTransactionProcessing, TransactionInquiryReportingandConsolidation, BranchMigrationDataExportandImport |
| TRANSACTION-OUTPUT | — | BranchMigrationDataExportandImport |
| TRANTYPE-FILE | — | TransactionInquiryReportingandConsolidation, TransactionTypeReferenceDataMaintenance |
| TRNX-FILE | — | AccountStatementGeneration |
| TRNXFILE | — | AccountStatementGeneration |
| TRNXOUT | — | BranchMigrationDataExportandImport |
| USRSEC | — | UserSecurityProfileManagement, ApplicationMenuandSignon |
| VBRC-FILE | — | AccountBalanceandTransactionProcessing |
| VBRCFILE | — | AccountBalanceandTransactionProcessing |
| XREF-FILE | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, TransactionInquiryReportingandConsolidation, BranchMigrationDataExportandImport, Unassigned-Programs |
| XREF-INPUT | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| XREF-OUTPUT | — | BranchMigrationDataExportandImport |
| XREFFILE-FILE | — | AccountBalanceandTransactionProcessing, AccountStatementGeneration, BranchMigrationDataExportandImport, Unassigned-Programs |
| XREFOUT | — | BranchMigrationDataExportandImport |
| XXXXXXXX.PROD.LOADLIB | — | CardAuthorizationDecisionandFraudManagement |
