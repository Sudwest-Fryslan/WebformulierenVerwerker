[![conventional commits](https://img.shields.io/badge/conventional%20commits-1.0.0-yellow.svg)](https://conventionalcommits.org) [![semantic versioning](https://img.shields.io/badge/semantic%20versioning-2.0.0-green.svg)](https://semver.org)

## [6.23.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.23.2...v6.23.3) (2026-12-22)

### 🐛 Bug Fixes

* CAReL-mapping volgens geldend contract v1.7 ([d2a7804](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d2a78049ff93e1a2f5798dd4bf70fdb0ac32f72f)), closes [#135](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/135) [#142](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/142)

### 📝 Documentation

* stap C CAReL in scopedocument en lokale test in werkwijze ([b15be78](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b15be7884553e925a1d877d6e37f27017122c316)), closes [#142](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/142)

### ✅ Tests

* formulierberichten A-E door de integratie voor CAReL ([bfcead6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/bfcead613d79bdf9de28b6a13e41dc4c85a23f72)), closes [#142](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/142)

## [6.23.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.22.2...v6.23.0) (2026-10-06)

### 🍕 Features

* beperk heeftAlsInitiator tot BSN, ruim overbodige extraElementen op ([4594f6b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4594f6bac9c7a87935d898bbdd3ba54fbc889e6e))
* breid heeftAlsInitiator uit met volledige aanvragergegevens ([8cae5b8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8cae5b8826b2c2cdb11594165da36b52f7a11e3b)), closes [#7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/7)
* dagdeel-structuur, eigenbijdrage-hernoeming en verplichte-veldvalidatie in CAReL-mapping ([0b8751a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0b8751a953d8dfc6005910e4aa79512f140b1044))
* dagen vervoer naar heen-/terugtijdstip, leerlingadres zonder eigen Ja/Nee-keuze ([dcc8a0c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/dcc8a0c96266637a39b1c2917d913abfffd5906e))
* geslachtsmapping via map-gender, onbekende waarde stopt de verwerking ([688ae32](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/688ae32ccea7f079e720f21fd4a0075447bd7d47)), closes [#108](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/108)
* leerlingadres altijd sturen + organisatievelden in CAReL-mapping ([c1ca033](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c1ca0330cb3532fd9413186735fb87929176159e))
* voeg heeftBetrekkingOp (leerling) toe aan CAReL-mapping ([56509eb](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/56509eb3ec8f7032774fdd9e87d6483dda0a069a))

### 🐛 Bug Fixes

* foutmeldingen bereiken de aanroeper, en trim werkt op meerdere knopen ([11684a8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/11684a8cf22364710344b058e514f02bb5fa4136))
* gebruik overal het vaste SWF/Logius-testBSN als aanvrager ([bbeae0f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/bbeae0f3d94c923a815bcfa7cbe5222781d35a9e))
* harde fout bij onverwachte structuur in de aanvraag-XML ([96d5a2c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/96d5a2c9ce3f51df0c605945b54fecf5c4672aa9))
* lees vervoer-tijden en leerlingadres uit de echte formulierstructuur ([a732d28](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a732d2892b86b617f136dbaf1d045722b89056b6))
* mapping leest de echte formulierstructuur, trimt waarden, volgt het contract ([e69d748](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e69d7483b1939b48c4559573fcf9cba198ce6146))
* verwerkingssoort zaaktyperelatie conform StUF-standaard, bronspelling Kodison ([6bc9a69](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6bc9a69ccbb4a9a940e84c4ed1b28d99623b8c7c))
* WSDL opslaanInk-operatie, dode legacy-operaties, foutafhandeling en credential-typo ([c744aca](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c744acad5f77f4184c1fac2d7204d42781a16f37))
* WSDL-contract, foutafhandeling en CAReL-mapping ([92c9191](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/92c9191105d2664b4dc04604eab8fceb053b8594))

### 📝 Documentation

* CAReL-scopedocument, meerwerk-specificatie en opschoning ([28c0eba](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/28c0eba4e3bb8a75a22a2f7cb55c43c6acdcd24f))
* controles vastgelegd die je vóór een pull request draait ([4697dd3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4697dd3d86b7caee76dea175f0066383ae55f66a))
* correctie framing — voorstellen i.p.v. 'geïmplementeerd/bevestigd' ([d4a2148](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d4a21489f4f760e3053f6dcd3ddbbe228896c43e))
* corrigeer TODO - Corsa-tests zitten al in nieuw SoapUI-project ([37edbcd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/37edbcd5f19e5bf2e0dcaf6fe4f90ca3c147be47))
* dagen vervoer omgezet naar heen-/terugtijdstip per dag (conform Lorenzo) ([af2709f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/af2709fbe868aead9ed47fb1a6867f1d0a10993b))
* dagen-vervoer-structuur consolideren als vastgesteld ([3ac5b71](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3ac5b7170cb542c12a9cba6c8de3ccd96deae761))
* expliciteren dat afwijkende Atabix-veldnamen bij dagen vervoer opgelost worden in de integratie ([a734214](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a7342148ca677a404c6c59694f9f7f15fd8f8207))
* lokale stubs opgenomen en de draai-controle uitgebreid ([4e075dd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4e075dd2548416352a4887c078984e105cb13cec))
* releaseproces aangevuld met de deploy- en terugvalafspraken ([3078756](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3078756ca799f26fc451e132669f9feb822e8b2d))
* schooladres BAG-conform in contract, bronveldnamen en aandachtspunten ([25ead9b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/25ead9bdbd35d6cd9b99265b6fba8d3ac84d3b9c))
* testladder, releasestraat en omgevingsbegrippen vastgelegd ([d231ab8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d231ab8c556fecfe2252d0dbc760980fd7378c36))
* veldencontract afronden met reactie Atabix-formulierbeheerder (3 sep 2026) ([cb3b485](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cb3b485ecc24db7ca793ad74f099e67306946909))
* verwerk reactie Lorenzo (Eljakim) op dagen vervoer, leerlingadres en adressplitsing ([60ce964](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/60ce9640d3d5b3c4ce93e91038365fb34aa9c0f1))
* voeg CAReL scopedocument en meerwerk-specificatie toe ([3ab00a3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3ab00a39712cc3aa4602bb6d2fadd7519d1bff3d))
* voeg TODO-lijst toe voor opschoning en structuur ([c36c1bf](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c36c1bfe8f4a75a6d9865dbaeeb50e295511706a))
* werkwijze voor integraties vastleggen + reviewproces WeAreFrank ([ea36ad8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ea36ad8cd0d274bb157c010ef845488213f9b790))
* WSDL-structuurfix (poging + rollback) en bijgewerkt overzicht ([dd1e088](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/dd1e088878abd93e584b54a0ac2a695256db9a2c))
* XSLT-commentaar verwijst naar het contract in de repo ([e16645e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e16645ebb5558dd2c3fcc9162d82dbfda44aceb9))
* zaakniveau toegevoegd aan het veldencontract ([66d91e1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/66d91e1b93562ffc7a0246ec56748d3c93fd2746))

### ✅ Tests

* CAReL-testberichten gelijkgetrokken met het veldencontract ([18dfc69](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/18dfc69ae2f259e4432c437b0430c605dafdc142))
* e2e-teststap toevoegen voor nieuwe dagdeel-velden in opslaanAanvraagNatuurlijkPersoon ([2fbda4a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2fbda4ab7ee970a80c83a508d65e12061aa27cb6))
* handmatig CAReL-testbericht + docs bijgewerkt met Eljakim-terugkoppeling ([7404c59](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7404c59da71ac28d599eb04d650cd2ae5fa73ae9)), closes [#7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/7) [#7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/7) [#6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/6)
* opgeschoond SoapUI-testproject voor CAReL/Corsa-koppeling ([394a86d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/394a86d24f0bf463cb16f4c18bce39166c03284e))
* SoapUI-testbericht bijwerken naar veldencontract van 1 sep 2026 ([ec3cd5a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ec3cd5a4a98834025734d4d185f1dc0ecf0da888))
* voeg 5 CAReL-voorbeeldscenario's toe aan Carel Endpoint TestCase ([cf697f5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cf697f5c46c1bca00ff1252b7afbe8fbe038bb75)), closes [#109](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/109)

### 🔁 Continuous Integration

* refactor semantic-release dependency management ([140237f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/140237fd6a9c4ad5f76236464afa3a0bd3e69b4a))

## [6.22.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.22.1...v6.22.2) (2026-05-22)

### 🐛 Bug Fixes

* missing new CAReL resources in GeneriekeFormulierAfhandelingTest.wsdl ([#107](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/107)) ([5d46a13](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5d46a13ad87526bf884cc87b6281fd675263903c))

## [6.22.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.22.0...v6.22.1) (2026-05-22)

### 🐛 Bug Fixes

* seperate url property for 'genereerZaakIdentificatie' and 'genereerDocumentIndentificatie' so that id's can be generated by openzaakbrug ([#106](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/106)) ([48b4862](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/48b486219399e18dfc4991287dec703b7838f06e))

## [6.22.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.7...v6.22.0) (2026-05-21)

### 🍕 Features

* implementatie integratie Kodision-2-CAReL ([#105](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/105)) ([b68ec41](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b68ec41f5395a080984db50b425e567bb2a6be30))

### ✅ Tests

* **compose:** add compose files for testing against openzaakbrug in combination with openzaak ([ec8628c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ec8628c02ff5066bee0f0f0357dea1eefc6051ee))

## [6.21.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.6...v6.21.7) (2026-03-02)

### 🐛 Bug Fixes

* Update Frank!Framework to 10.0.0 ([017d5e0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/017d5e0886ae3c2317c9acf9457631280d6fb3e6))

## [6.21.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.5...v6.21.6) (2025-11-10)

### 🐛 Bug Fixes

* Update framework to 9.1.1 ([5684a44](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5684a4465d53dea77742ddbde4bf6defbb55d1ce))

## [6.21.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.4...v6.21.5) (2025-06-19)

### 🐛 Bug Fixes

* Merge pull request [#101](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/101) from Sudwest-Fryslan/update-ff ([750556c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/750556c3a7f37b3fd7f085f83be5de35ec53ea15))

## [6.21.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.3...v6.21.4) (2025-03-24)

### 🐛 Bug Fixes

* add rolemapping to volumes ([f23bb35](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f23bb358e5786ca1b8c9ce747d68d2c90d7e5fcb))

## [6.21.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.2...v6.21.3) (2025-02-12)

### 🐛 Bug Fixes

* revert prod url ([e99f73c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e99f73c62107a109d1bdd59c9da72a95b4a0175b))

## [6.21.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.1...v6.21.2) (2025-02-06)

### 🐛 Bug Fixes

* set ff version to older version ([f2399f2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f2399f28570536f5d4f9a67ec05570f76f7292f9))

## [6.21.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.21.0...v6.21.1) (2025-02-06)

### 🐛 Bug Fixes

* update to 9.0.0 ([2705f4c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2705f4c361b8506693b63af4accfad262f331555))

## [6.21.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.7...v6.21.0) (2025-02-06)

### 🍕 Features

* Merge pull request [#98](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/98) from Sudwest-Fryslan/enable-opslaanink ([a91b2cd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a91b2cda1e208aaa93baab05fd5af317b6967f1e))

## [6.20.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.6...v6.20.7) (2025-02-05)

### 🐛 Bug Fixes

* add custom ladybug columns ([ae67592](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ae67592b3985ac03e813f99950dbc1ade5d277d4))

## [6.20.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.5...v6.20.6) (2025-02-05)

### 🐛 Bug Fixes

* revert property username to user ([0a30e75](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0a30e752aa59fcfd520aa1042ec91b3b4ad1947f))

## [6.20.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.4...v6.20.5) (2025-02-05)

### 🐛 Bug Fixes

* bump ([3846720](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/38467202e1a0ddb3d17773f52b47f586fe98d3a3))
* update user to username ([36c94a9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/36c94a987a993c00e0e0b619ee6124871f41a29e))

## [6.20.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.4...v6.20.5) (2025-02-05)

### 🐛 Bug Fixes

* update user to username ([36c94a9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/36c94a987a993c00e0e0b619ee6124871f41a29e))

## [6.20.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.3...v6.20.4) (2024-12-11)

### ✅ Tests

* update WSDL references to be dynamic ([8158a9c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8158a9c69054bd0e2b911ba83bbf6ab92112eee5))

## [6.20.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.2...v6.20.3) (2024-12-10)

### 🤖 Build System

* **dependencies:** bump the docusaurus group ([729b76e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/729b76e7ce7c367e19b58aa20579ab267c487f63))
* **dependencies:** bump the github-actions group across 1 directory with 10 updates ([58a5804](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/58a5804e4bd636883a8c82654cbe766962953b09))

## [6.20.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.1...v6.20.2) (2024-12-10)

### ⏩ Reverts

* Revert "ci: remove old workflows" ([771a66c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/771a66cd8bf9015d7d1faa815879a631ca0dbd09))

### 🔁 Continuous Integration

* add build info writer ([f734dc3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f734dc301d3ad2c24c798ebb9c527c23bd3bcb5c))
* replace with old work ([4d7c44c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4d7c44c0bf744228df7d2ac23209f9046dd01644))

## [6.20.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.20.0...v6.20.1) (2024-12-10)

### 🔁 Continuous Integration

* fix token ref ([3bde542](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3bde542fd7bdc3adbdfb336ecea65452c40cc9c5))
* remove old workflows ([59c47ed](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/59c47ed6bd5c6fc9724e304d1735d508a871fcff))

## [6.20.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.6...v6.20.0) (2024-12-09)

### 🍕 Features

* add skeleton project as upstream ([8b6f64a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8b6f64ac6a4847bbcb84626bc0cd4107495a7a97))
* add timezone property in env ([76a66b5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/76a66b5d9eef96a9ce0a18cb13ccd2e6821a3148))
* docusaurus documentation website ([85aabd8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/85aabd8c1aa1af8724da150ec8a502ca5ae5b7a3))

### 🐛 Bug Fixes

* add dummy pom.xml so that frank!runner recognizes the project structure ([e6453e5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e6453e5858703f9b2f4905e53420a7e909436a37))
* cookiecutter raw tags in ci/cd workflow files are not replaced ([a421bfa](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a421bfacbb45685eecadc601294c6a0f4d007401))
* credential.properties not found when using frank!runner ([1ceacb8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1ceacb8f4d4ad43878e636aeb9be9eae5b7d44bd))
* custom code builder stage for missing jdk in ff image ([98de7ca](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/98de7ca278db998cda71940cb6aebc012a2fff2f))
* frank!runner not using credentialfactory and credential.properties path when outside resource folder ([64d94ee](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/64d94ee34f5a521f8106fad1ff39520290e1e5b1))
* h2 database permission denied when mounting h2 folder with newer Docker versions ([fc83698](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/fc83698880f6b93972bf758b4c84ed255f869a5a))
* remove .env from gitignore ([5511a9b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5511a9bff9a843e19fe13628bcfa73771c5dfba6))
* remove .example suffix from .env file so that the .env work out-of-the-box ([7dacfc8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7dacfc8676f165a32c47b56b8532e103c5903f65))
* remove copy paste artifact in configuration.xml ([2e55456](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2e55456a2cbbd4b851d4ea0542739036dac177a3))
* remove release workflow conventional-commits preset version lock ([8e3e6ce](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8e3e6cef0176547da2d2b9cedbef43d1c10f3dfd))
* run docusaurus-release only after release job succeeded ([8246300](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/82463009428d9f62ae3d60a17ed5a3971d25fd0e))

### 📝 Documentation

* **readme:** add instructions ([0953baa](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0953baa88f47e6d72e546c2b59bd8c3ba94f62dd))
* instructions in CONTRIBUTING.md for local development with Docker Compose ([55b6b24](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/55b6b24e588a023f850ebae12d4423542958c2a7))
* instructions in CONTRIBUTING.md for merging changes from skeleton repo into project repo ([9afd7b6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/9afd7b6d39acc107fa2cdfe03858e30841db1b06))

### 🎨 Styles

* remove double comment on custom code javac section ([d8f7279](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d8f72797e34547310285e354270dc8b3b3718afd))

### 🧑‍💻 Code Refactoring

* 'docs' conventional release tag results in patch release instead of minor ([a1087b6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a1087b62401f0d00b55cced62198d54cebb13b71))
* change name of GITHUB_PAT to WEAREFRANK_BOT_PAT due to new GitHub naming constraints ([0c36a22](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0c36a22c1bbea81e49ac8178b51738cd3bbbd161))
* enable Docusaurus Mermaid support by default ([0866bc8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0866bc8f5a31ca86e933cc38c708868b87f8f480))
* fix dockerfile linter warning 'as' to 'AS' in FROM statements ([238d92d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/238d92dfa99f15bc57b77dbb7a086ed51a6674e0))
* remove .env from repo and replace with .env.example ([4878047](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/487804773312bf8b508a8ae478c61b30a1f4d58b))
* spit docker-compose in an example and development docker-compose and move common environment vars to dockerfile ([ccae941](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ccae941fc323ac636f160bb817abc3e47649c8ae))

### 🤖 Build System

* **dependencies:** bump actions/download-artifact ([2ea5b78](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2ea5b78afec97e0beda8c9677f3fe1e284dca3bc))
* **dependencies:** bump docusaurus version to 2.4.0 ([a19101d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a19101dbd256bd4290145ca606a29296095af055))
* **dependencies:** bump the github-actions group with 2 updates ([#9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/9)) ([96212d7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/96212d7f9c6cd9a6022f8636170a19a72d5dc24d))
* **dependencies:** bump the github-actions group with 3 updates ([6521a36](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6521a36a98a34d0f964caf207ab4cd78ef0ae806))
* **dependencies:** bump typescript ([5c8e311](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5c8e311207d7da46b056e47543c5f798369a5d9a))
* fix dockerfile custom code stage not being commented out by default ([bf7dd8c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/bf7dd8c0b671952cd417c124a82a74abddbd6670))

### 🔁 Continuous Integration

* automatically bump the Frank!Framework version on a weekly basis ([0c11767](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0c11767380fe0c28aa4fde2406436426aca93eda))
* configure dependabot to update github-actions on a weekly basis ([5bd77dd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5bd77dd20db375c9fff04b63de38a2a5073db395))
* fix 'bump-ff-version' workflow schedule syntax ([66d4e2b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/66d4e2b084902a8df253ffd7e5554a4cc9259ab8))
* lock ci-cd-template workflow versions to commit hash instead of main branch ([6d3595f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6d3595f2798e4e7df8dfdde0d4e531274fac8e79))
* lock conventionalcommit preset to v7.0.2 due to conventional commit breaking change ([8c093b7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8c093b742bd39e3f3d73f783a2e03c8d23440887))
* use pat in analyze-commits job during release ([47a1f72](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/47a1f7268a47dd1bccba8fa64f63424fdf221792))
* use waf bot pat token for bump-ff-version workflow due to permission issue with ci checks in the created pr ([9f50042](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/9f50042a13d6135544af4ff1d36fa3fbd0ae360d))

## [6.19.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.5...v6.19.6) (2024-11-28)

### ⏩ Reverts

* Revert "refactor: replace old database driver with postgres" ([5ea1b1c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5ea1b1ca287ef6fcb7350787f852e31194ac7146))

## [6.19.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.4...v6.19.5) (2024-11-28)

### 🧑‍💻 Code Refactoring

* replace old database driver with postgres ([cfb7b7c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cfb7b7c8626f12ab3a7bd3fabf3a34e76768d54d))

## [6.19.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.3...v6.19.4) (2024-11-28)

### 🧑‍💻 Code Refactoring

* adjust ladybug db params ([10408e1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/10408e181780fa18d8a79262fcfc02a16b2e92f5))

## [6.19.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.2...v6.19.3) (2024-11-28)

### 🧑‍💻 Code Refactoring

* removed dummy ip ([ac04189](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ac04189459d44de871f7fdf7c62319f88b38b1db))

## [6.19.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.1...v6.19.2) (2024-11-28)

### 🐛 Bug Fixes

* reinstate database connection ([730d11f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/730d11fc1b761e0630b2b99e9b18a53df358b733))

## [6.19.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.19.0...v6.19.1) (2024-11-28)

### 🧑‍💻 Code Refactoring

* add WSDL for soapui ([2566ca5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2566ca5d8503121ffa92b69f9539aed0b5fda3c5))

## [6.19.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.18.1...v6.19.0) (2024-11-28)

### 🍕 Features

* add new function opslaanInk ([70a8850](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/70a8850a1e894a16907009295778b4fa843420f9))
* improve error handling to support non-xml ([2bcd6fe](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2bcd6fe66e00a61fb76ea8bd0f3ec5ea01901b5e))
* improved version response ([24e9ad3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/24e9ad318c78f76402195379900da964bd63358c))
* rework info output ([f2ce2b8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f2ce2b82d4e1d90f21d5f8c898138648d9d9767c))
* update project structure ([f7c61cb](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f7c61cb364a6b4cb13c169a66727cf576556f2c9))
* update project structure and error handling ([c0597e5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c0597e54f6a01871cff9880b196a5ce4dbc57cd0))

### 🐛 Bug Fixes

* add missing error handling pipe ([7fb9982](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7fb9982db5ec75fe44c9998f0bdda5ec3a5fb80a))
* repair dockerfile ([1697fb4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1697fb4fa904f56384cf7929a0eeb404f3390f36))
* resolve issues with no xsl found ([b0717fd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b0717fd65f5e94cb6abfe62700b5852043bedeb9))

### 🎨 Styles

* code formatting ([ff93240](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ff9324073ce64074ce3c4b0e01a674acc0bad302))

### 🧑‍💻 Code Refactoring

* add cors properties ([b4c6dc5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b4c6dc58357c40241ae549929dd79a2de8c264b5))
* add default database auth values ([7b88527](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7b885279e8d1ab6aa5729fdf6b169f0d36c053d7))
* add retries and retrydelay to ALL lockers ([bbafc30](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/bbafc30ee78f154a1df77bc00f1efc42ce6eb5f1))
* adjust example .env ([cd55cfd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cd55cfd51c8b9e37ccf51645a3a0fd1353e7e46b))
* better server overview in info ([7fcb52d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7fcb52d8ae004385d36a54af2ce026ee8e5e1f85))
* increase timeouts by 2500ms ([2641f61](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2641f615093f7437c53d5ee4eec7211894b9d3d4))
* remove illegal or default arguments ([b889eee](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b889eee89ec728345f2e7617cb948ec438805415))
* remove sources of warnings ([2094b3a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2094b3a11909aa39c96df20c2657e8ca33ad4565))
* remove standard inclusion of database ([5528019](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/552801956fd9cf916da45a73a06ebfeaa1ca5c1d))
* set database use per stage ([f5e4dd8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f5e4dd851b6650a51008f68895b0405afc86db40))
* set up local testing with Docker ([23bc17d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/23bc17daddfdaca6d25ef75658ee0e65b4d8c417))
* set up test dabatase ([5718188](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/571818804ee40902bc7e260f5d9bab75513b84ea))
* suppress warning ([63d5ca9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/63d5ca9a8df47079383e438ea81630920f0a5312))

### ✅ Tests

* fix and update tests ([6f8f904](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6f8f9047edd0f282d2a015c91288111bacf4ecc5))
* overhaul testsuite ([a07d225](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a07d225fc9854a3f606eecfb7845016c65c7c392))
* remove duplicate tests ([a77c4c5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a77c4c550aaf0161cfd69042e20ab66fd3406785))

### 🔁 Continuous Integration

* update ci-build.yml ([ce27444](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ce27444e07287721626dda85b5c5e3524eee93ca))

## [6.18.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.18.0...v6.18.1) (2024-11-14)

### 🧑‍💻 Code Refactoring

* add cors properties ([dc64e92](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/dc64e92eb83b2708f7cd6be0e52ee3226322eba1))

## [6.18.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.17.3...v6.18.0) (2024-11-11)

### 🍕 Features

* update f!f to 9.0.0-20241108.115210 ([3dd822c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3dd822cd1993d2cd2a549ea3c683795e67ed9912))

## [6.17.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.17.2...v6.17.3) (2024-11-04)

### 🧑‍💻 Code Refactoring

* update f!f minor ([2a1aa53](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2a1aa539647eb3687dd3e5442dbc29e898579d68))

## [6.17.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.17.1...v6.17.2) (2024-10-28)

### 🧑‍💻 Code Refactoring

* relocate auth properties ([5cfb270](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5cfb270e4984e3e437207461e382d87ced996d63))

## [6.17.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.17.0...v6.17.1) (2024-10-28)

### 🧑‍💻 Code Refactoring

* disable console auth ([52c60bf](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/52c60bf64fbf20274730ec7407a5bfe4021430a1))

## [6.17.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.15...v6.17.0) (2024-10-28)

### 🍕 Features

* update f!f to 8.3.0 ([7e69134](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7e691341ba727fb683c8b1a68d17d515a06a16dd))

### 🧑‍💻 Code Refactoring

* disable ladybug database usage ([02b4834](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/02b483483b459069adca8ca28d189e458be7dc5b))

## [6.16.15](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.14...v6.16.15) (2024-10-24)

### 🔁 Continuous Integration

* update ci-build.yml ([a0845d2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a0845d29aa31219d74de6ec6c713e7e6793e3c16))

## [6.16.14](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.13...v6.16.14) (2024-10-24)

### 🧑‍💻 Code Refactoring

* adjust WSDL location ([2c483a4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2c483a462dd38cbdbb2d86b5b6ff569ce5b11508))

## [6.16.13](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.12...v6.16.13) (2024-10-09)

### 🧑‍💻 Code Refactoring

* add dossiercode and afgehandeld to P WSDL ([abda1c7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/abda1c733284f8fe984b3c1c86b088431a4dee8b))

### 🔁 Continuous Integration

* update download-artifact ([4071274](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4071274eeb12e57bbce48ec5ead5ed8e3fb2cf57))
* update upload-artifact ([d4a51ac](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d4a51aceefbcd5005fe9ec73bdfd8ac997159596))

## [6.16.12](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.11...v6.16.12) (2024-08-12)

### 🐛 Bug Fixes

* registratienummer obtained from incorrect element ([f9cb50e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f9cb50ebe5fc914902f2a1a6e11edab11641e65a))

## [6.16.11](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.10...v6.16.11) (2024-08-12)

### 🐛 Bug Fixes

* registrationID not accessed by ModObjectRelation ([b60fd3a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b60fd3abba1c195a6730771d44370c40234d1a10))

## [6.16.10](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.9...v6.16.10) (2024-08-08)

### 🐛 Bug Fixes

* incorrect objecttype and relationtype ([dc9b4ee](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/dc9b4ee434935eb293d235e7b9d3bccf058fef0a))

## [6.16.9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.8...v6.16.9) (2024-08-06)

### 🐛 Bug Fixes

* xpathexpression accesses incorrect element ([e7b5754](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e7b57542df0d3d166b1734a9953966145a983210))

## [6.16.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.7...v6.16.8) (2024-08-06)

### 🧑‍💻 Code Refactoring

* apply getInputFromSessionKey to opslaanInkNatuurlijkPersoon ([e65f7da](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e65f7dae114afe829625dcd04bdf6feec1f7626a))

## [6.16.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.6...v6.16.7) (2024-08-06)

### 🐛 Bug Fixes

* ifDossierId check receives incorrect input ([9888601](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/98886017b58f550ab51917882916486b59ae0882))

## [6.16.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.5...v6.16.6) (2024-08-06)

### 🧑‍💻 Code Refactoring

* apply string change to configuration level wsdl ([2ad1833](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2ad1833bbb4c750fd781e57dc75ac8dacdc8f00c))

## [6.16.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.4...v6.16.5) (2024-08-06)

### 🐛 Bug Fixes

* change WSDL element typing to prevent duplication ([6f4457b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6f4457b4a4cdfe33ff50486bacacb299d572a91a))

## [6.16.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.3...v6.16.4) (2024-08-01)

### 🧑‍💻 Code Refactoring

* add new fields to TEST wsdl ([74fdd23](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/74fdd23936ec797651432d9bcdb8585ae7088f7a))

## [6.16.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.2...v6.16.3) (2024-08-01)

### 🧑‍💻 Code Refactoring

* update WSDL to reflect new fields ([45bca18](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/45bca18f4f19bae4708bd94fd501788f2d52024a))

## [6.16.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.1...v6.16.2) (2024-08-01)

### 🐛 Bug Fixes

* prevent access to pipes when dossierId is null ([45ac5cd](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/45ac5cde0c96233eec3ee07667aedf14a33bbac4))

## [6.16.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.16.0...v6.16.1) (2024-08-01)

### 🐛 Bug Fixes

* prevent unnecessary execution ([96aed63](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/96aed638afa3fa0cbb4cd97272a6fd6f3a7bd37b))

## [6.16.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.15.4...v6.16.0) (2024-08-01)

### 🍕 Features

* add dossier compatibility ([f4050ec](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f4050ecce63d10649852c2d74af9be7907c68e75))

### 🐛 Bug Fixes

* prevent incorrect data source ([d87c748](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d87c748aa88fa490ce26fe7735dd1c973b0ac318))

### 🧑‍💻 Code Refactoring

* add clarifying comment ([bb50b6c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/bb50b6c83a21883dcd374119b2503b091e033185))
* remove dossiercode from CreateMetaDocument ([f466b54](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f466b54f43881ce6b80cfbad643b5d7a2abed19c))

### 🔁 Continuous Integration

* add conventionalcommits override ([1ff4129](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1ff4129b2e5cb97794432adf3c7ccc85a90bfb45))
* remove more version locks ([7e06050](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7e06050c44219b5e16937e1271a60ceeb0319e55))
* remove version specification for dependencies ([e111e4f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e111e4fe18fc654967a96e79fa5630e28c0f94dd))

## [6.15.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.15.2...v6.15.3) (2024-03-29)


### 🐛 Bug Fixes

* apply date fix to all stores ([d49b1b5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d49b1b524a016ed64e3113dec83b66240ca48470))

## [6.15.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.15.1...v6.15.2) (2024-03-29)


### 🐛 Bug Fixes

* attempt to fix date error ([5d97e63](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5d97e6383ad4401dd2ecdf902f6c64277df63a9d))

## [6.15.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.15.0...v6.15.1) (2024-03-28)


### 🐛 Bug Fixes

* prevent Ladybug database errors ([d84861b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d84861b9cf2ebdde2d9ff1626d12a5dbffd7574c))

## [6.15.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.14.0...v6.15.0) (2024-03-28)


### 🍕 Features

* update to 8.1 ([bf414d1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/bf414d128daea5f94d0a1c5da3cc7e239294e77b))

## [6.14.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.13.8...v6.14.0) (2024-02-23)


### 🍕 Features

* add new session test files ([251973f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/251973f86163b1fed3423be6afe22ef84e7432cc))

## [6.13.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.13.7...v6.13.8) (2024-02-06)


### 🧑‍💻 Code Refactoring

* re-add maxConnections ([0f54501](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0f54501b160efada69d9bd6eb7a30c189c1e8b0f))

## [6.13.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.13.6...v6.13.7) (2024-02-06)


### 🧑‍💻 Code Refactoring

* no maxconnection but timetolive ([2bfbe8f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2bfbe8f1ebcbf36e2ba2a1a2b89a537974a44b9c))

## [6.13.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.13.5...v6.13.6) (2024-02-06)


### 🧑‍💻 Code Refactoring

* add connectionTimeToLive ([3c1e998](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3c1e9983e33ebb54612b04fab0ca636e4d01dceb))

## [6.13.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.13.4...v6.13.5) (2024-02-06)


### ⏩ Reverts

* Revert "Revert "dockerfile changes"" ([a64f056](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a64f056ad463b9d6890985045c686e825fbec112))
* Revert "refactor: remove custom code in dockerfile" ([902d5b6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/902d5b642d50bc566956a08b49bdeb097b6ce3f5))
* Revert "chore(patch): release 6.13.2 [skip ci]" ([6ed59f0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6ed59f05d47ed1bd27b291e7abe43fe705aee2f6))
* Revert "Revert "Revert "connection pool research""" ([701d085](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/701d0853fa205377d1d4684490ae4d343607871c))
* Revert "fix: incorrect dockerfile" ([8597390](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8597390ef3097ec9f6468a23e39d7e34f4cbd37c))
* Revert "refactor: add sharedResources" ([59c0d3b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/59c0d3bf0d039843ddfbcd597e2e630fcd50ffef))
* Revert "chore(patch): release 6.13.4 [skip ci]" ([ca1d65f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ca1d65fb29d2e72fa00a43ee130b5154a6fe1e98))


### 🧑‍💻 Code Refactoring

* dockerfile fix ([84fece9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/84fece99fbe26de246572e1a64a05bd82029c4e1))
* set maxconnections ([beee814](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/beee814d346476fd2fdc79100ad3008ff4c277d4))

## [6.13.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.13.0...v6.13.1) (2024-01-24)


### ⏩ Reverts

* Revert "connection pool research" ([ab9fea4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ab9fea4c78200fa36526ffb3e2158c88b809e953))
* Revert "locker changes" ([d0deaf1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d0deaf1100c4c97a6db4ad3b00753447da52b151))
* Revert "dockerfile changes" ([8aac3e8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8aac3e835722e146c67ce05e2042a1dd69d42a29))
* Revert "feat: trigger publish" ([1e6308b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1e6308b8702cfa1372bd013608e13cac26d2670f))

## [6.13.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.12.2...v6.13.0) (2024-01-24)


### 🍕 Features

* trigger publish ([5d66ead](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5d66eada7ec367430bbc669c9ff01425e9772900))

## [6.12.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.12.1...v6.12.2) (2024-01-17)


### ✅ Tests

* update test project ([e58df3d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e58df3d8ebd8b950f8031dc9541ae6f9a3e5140b))

## [6.12.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.12.0...v6.12.1) (2024-01-17)


### ✅ Tests

* repair SoapUI project ([8fdf668](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8fdf6689bb192f5628c9a80831c48a40b5175f50))


### 🔁 Continuous Integration

* update node ([064b375](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/064b3758b4948f46b76dfdff2d1358f4492355e9))

## [6.12.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.11.4...v6.12.0) (2024-01-12)


### 🐛 Bug Fixes

* return Postgres compatibility ([d0a2bf0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d0a2bf030a98f62aa900b282cbeb1856dc33e13c))


### 📝 Documentation

* remove outdated files ([f38aa99](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f38aa9990d7abeed9995951844a4c95c0d9f6b8e))
* update README ([7d7c626](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/7d7c626e9939b89aec4688374835d0f69ecf021a))


### 🧑‍💻 Code Refactoring

* formatting ([890d4d8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/890d4d85db45ae83e048d8ff173556b2fafbe10e))


### ✅ Tests

* add reworked soapui testsuite ([01b0c17](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/01b0c177787cd6a6ceacff4e2a90e3aa242f06f7))
* remove obsolete Larva tests ([d0c836c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d0c836c498cd59aab318a8823869176462b350f6))

## [6.11.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.11.3...v6.11.4) (2024-01-11)


### 🐛 Bug Fixes

* make queries compatible with h2 ([affe07f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/affe07fefd088a41a2116a6b40b6600187e6ae5a))

## [6.11.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.11.2...v6.11.3) (2023-12-11)


### ⏩ Reverts

* Revert "refactor: remove SharedResources" ([81299d7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/81299d7827d4dde2480c0d6c1e072d92f9eb5d1c))
* Revert "refactor: remove sharedResourceRef attribute" ([99fd33f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/99fd33f7e4969844e8c6668f19b12697bd76a9ba))

## [6.11.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.11.1...v6.11.2) (2023-12-11)


### 🧑‍💻 Code Refactoring

* remove sharedResourceRef attribute ([482ab3e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/482ab3ee43989fa98f6ae0525c674873a52c64d6))
* remove SharedResources ([3e2754d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3e2754dee66b801be5148bee0c38907e775b640c))

## [6.11.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.11.0...v6.11.1) (2023-12-11)


### 🧑‍💻 Code Refactoring

* remove excess forward ([1b8cb8c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1b8cb8c9eccece74ece1dcf76384a089006dba13))


### 🤖 Build System

* update versions ([c6e2342](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c6e2342f418c3ce180f729ca5b29733cb75e77af))

## [6.11.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.10.2...v6.11.0) (2023-11-30)


### ⏩ Reverts

* Revert "build: change ff version" ([1dc753d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1dc753d48962bd03ddb5c9b39e75cb0eb6a7129d))


### 📝 Documentation

* update README.md ([df81034](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/df8103443259ba3ebca97859c36c07c063910cbe))

## [6.10.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.10.1...v6.10.2) (2023-11-10)


### 🤖 Build System

* add libs necessary for HIP support ([ca0802b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ca0802b537ab60a9b0c073c93064147b6a055575))
* change ff version ([0d1f433](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0d1f43366f68b05c96c4039ae20f328684af90ef))

## [6.10.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.10.0...v6.10.1) (2023-10-06)


### 🐛 Bug Fixes

* prevent soap unwrap error on disconnect ([73be892](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/73be892989d63f392fc789504b5015b8302968f5))

## [6.10.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.9.0...v6.10.0) (2023-10-05)


### 🍕 Features

* upgrade f!f version ([cd0d8aa](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cd0d8aa5b1188597dce0597b8653baff0ca57b52))


### 🐛 Bug Fixes

* numRetries not working ([c207550](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c2075505f177eb802c91b02f5fe300bdf6b8997e))


### 🤖 Build System

* disable custom class loading ([dcde777](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/dcde7772ab72b3fae0388a93e9fa687982bb3e0d))

## [6.9.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.9...v6.9.0) (2023-10-04)


### 🍕 Features

* add prevent NPE on locker ([414d5a9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/414d5a90ae89fd7794c7df6371f0c0a6efd9dd81))

## [6.8.9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.8...v6.8.9) (2023-10-04)


### 🐛 Bug Fixes

* version correction ([0753a5b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0753a5bf9ccde721710650bef4dc047902d7ea4b))


### 🤖 Build System

* update F!F version ([b6c8e45](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b6c8e450fa8f6393b403db7bbd6ba490e0b15e31))

## [6.8.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.7...v6.8.8) (2023-09-11)


### 🐛 Bug Fixes

* Remove methodType from HttpSession ([5e54bd2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5e54bd2fd70912c722db0c8ee0c958f407a9e95a))

## [6.8.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.6...v6.8.7) (2023-09-08)


### 🎨 Styles

* replace tabs with spaces in config files ([4c73632](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4c7363297544a324007b7f86af519f7feaf03599))

## [6.8.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.5...v6.8.6) (2023-09-08)


### 🧑‍💻 Code Refactoring

* remove unused files from custom code ([c05a06f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c05a06fe2fe6c0f11a52ed6a6e2ea6c594ce5ad1))

## [6.8.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.4...v6.8.5) (2023-09-08)


### 🐛 Bug Fixes

* replace custom code with new f!f function ([3a4404b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3a4404b1b7e6060710856222a6216aeb0bace7fe))
* shared resource doesn't allow url ([f89287c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f89287cabf25bf8f09ad3bd0a66691422671c0a5))

## [6.8.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.3...v6.8.4) (2023-09-07)


### 🐛 Bug Fixes

* compile error (add HttpSessionBase.java to Dockerfile) ([ab356d7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ab356d76700729877b8496e4c202d744bc69bbde))
* connection pool doesn't recover from closed connection ([1250f3b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1250f3b7acbe10bd301c390df0cc8eba7e144e93))

## [6.8.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.2...v6.8.3) (2023-09-07)


### ⏩ Reverts

* Revert "build: remove custom code and upgrade framework" ([3b2a0ed](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3b2a0ed1a82dfda100186113138d415f198b0471))

## [6.8.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.1...v6.8.2) (2023-09-07)


### 🤖 Build System

* remove custom code and upgrade framework ([a696bb1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a696bb1e32199682098f6816a97345834a34e0f4))

## [6.8.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.8.0...v6.8.1) (2023-09-07)

## [6.8.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.6...v6.8.0) (2023-09-06)


### 🍕 Features

* add T WSDL ([b0c7482](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b0c748230ecaf5c167f788da17e6a6118ee40cb6))

## [6.7.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.5...v6.7.6) (2023-08-31)


### 🐛 Bug Fixes

* prevent error when two concurrent calls are made ([c2cdde1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c2cdde15dbe7a82f20b3ef096e95ece16649b081))


### 🤖 Build System

* Update ci-build.yml ([777b8c8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/777b8c86fc114e45ff7629d5f9a9c652a477b819))

## [6.7.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.4...v6.7.5) (2023-08-14)


### 🧑‍💻 Code Refactoring

* switch WSDL address to P ([59ea1d5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/59ea1d52ab2b4de62e6e969a991e25188d3c109e))

## [6.7.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.3...v6.7.4) (2023-08-07)


### 🧑‍💻 Code Refactoring

* adjust error handling ([47ee6a8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/47ee6a89a4b4ca2c26a685fdbafeb3de21a277b9))

## [6.7.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.2...v6.7.3) (2023-08-02)


### 🧑‍💻 Code Refactoring

* correct error XSLT ([1c95f7a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1c95f7a6d7d01d2d02562dadee071420c5376ad1))

## [6.7.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.1...v6.7.2) (2023-08-02)


### 🧑‍💻 Code Refactoring

* add checker to SendToCorsa4 ([2ee8a82](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2ee8a8201dc196d5174808f362088ab4c828c822))

## [6.7.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.7.0...v6.7.1) (2023-08-02)


### 🧑‍💻 Code Refactoring

* correct forwards on checks ([c28d3ab](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c28d3abf2425aa7c2106417889475d6eeb4d39a0))

## [6.7.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.11...v6.7.0) (2023-08-02)


### 🍕 Features

* overhaul error handling ([a916d3c](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a916d3c0b49183be9a7b92da6f613bafcd1178ca))

## [6.6.11](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.10...v6.6.11) (2023-08-02)


### 🧑‍💻 Code Refactoring

* remove comment ([e5ea0f3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e5ea0f38e5b4cb34dd4ceef66519a78bd858a526))

## [6.6.10](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.9...v6.6.10) (2023-07-11)


### 🧑‍💻 Code Refactoring

* adjust timeouts ([18826bc](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/18826bc45bbc11def08fb4fc3e07e9f626ddf9eb))

## [6.6.9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.8...v6.6.9) (2023-07-10)


### 🧑‍💻 Code Refactoring

* remove afzender from bijlage ([cfc1b00](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cfc1b003bc6f0a9bc4ae4f337a08f4aaf2b28ef2))

## [6.6.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.7...v6.6.8) (2023-07-06)


### 🧑‍💻 Code Refactoring

* remove param ([0829bfe](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0829bfed061804d17b3014188f9b6adbfd4eeba8))

## [6.6.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.6...v6.6.7) (2023-07-06)


### 🧑‍💻 Code Refactoring

* replace WSDL address ([fa565ec](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/fa565ecc994054c07bd2de83fb66c882174f56e6))

## [6.6.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.5...v6.6.6) (2023-07-06)


### 🧑‍💻 Code Refactoring

* change WSDL address ([cf7ec07](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cf7ec07bbd42787f8b02eb6abcf05d81f9efc9c4))

## [6.6.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.3...v6.6.4) (2023-07-05)


### 🐛 Bug Fixes

* use older FF! base image ([1156dc5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1156dc58362136da20da26e1674943647d9a2b0b))


### ⏩ Reverts

* cherry pick old custom classes and remove new ones ([5525216](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/552521669952fc097670f830438726a0c2f81556))

## [6.6.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.2...v6.6.3) (2023-07-05)


### ⏩ Reverts

* Revert "refactor: add relationID to CreateMetaDocument" ([3d9ad26](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/3d9ad263140dd3c57c8515ede1a6cfe00cbe4a58))

## [6.6.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.1...v6.6.2) (2023-07-05)


### 🧑‍💻 Code Refactoring

* rubricID change ([6b45ddc](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6b45ddcbbbe36564744eeaf1754febf0490176b7))

## [6.6.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.6.0...v6.6.1) (2023-07-05)


### 🧑‍💻 Code Refactoring

* change name value in CreateMetaOrganisation ([8c95392](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8c953921df83c0f9016f887eedc2f837abdccf8a))

## [6.6.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.8...v6.6.0) (2023-07-05)


### 🍕 Features

* add additional information to error response ([2b9c2f6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2b9c2f6bcad7a189acc2ad22a690eddd05de9986))


### 🐛 Bug Fixes

* prevent errors from causing errors ([26eb6e4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/26eb6e489cf5c0ec62c74d2a8926ec44244b22bc))

## [6.5.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.7...v6.5.8) (2023-07-05)


### 🧑‍💻 Code Refactoring

* add relationID to CreateMetaDocument ([f163e0b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f163e0b3a56ae0841859de282d256674b50cbb9a))

## [6.5.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.6...v6.5.7) (2023-07-04)


### 🐛 Bug Fixes

* connection pool shut down ([9944019](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/9944019960c893ce6d383d95010e5c5e983bc00e))

## [6.5.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.5...v6.5.6) (2023-07-04)


### 🧑‍💻 Code Refactoring

* pipe path fix ([42c6fae](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/42c6faee55f276ce9f584be05fa77fee7dcce6c1))

## [6.5.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.3...v6.5.4) (2023-07-04)


### 🐛 Bug Fixes

* incorrect XSLT element ([a390eae](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a390eae9fde47b6cb2a49267fd9592357cfc54c2))

## [6.5.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.1...v6.5.2) (2023-07-04)


### 🐛 Bug Fixes

* enable SOAP validation again ([#54](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/54)) ([17ab996](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/17ab99662af4cbaa487abd690f18bb7eabf949dc))

## [6.5.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.5.0...v6.5.1) (2023-07-04)


### 🧑‍💻 Code Refactoring

* change object type for company registration ([6418228](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/64182285daac0e90f56ea3d237acb10b777564b8))
* limit query to 1 result ([63fc149](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/63fc149a693181cb56e883acdb0e59ae35da4496))
* skip pipes if no afzender ([6ac45c1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6ac45c148ee472288d4cc5b9cbf5e88294de47c9))

## [6.5.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.4.1...v6.5.0) (2023-07-03)


### 🍕 Features

* version publiccode.yaml automatically ([6e4864d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6e4864d0d59ec6daefbcebdca0ed850de495a7b3))


### 🐛 Bug Fixes

* check in publiccode.yaml ([a4c08d9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a4c08d961895d7c36ea2bd8fd7c6c8d44832a9d9))
* CI/CD should check in configurations/WebformulierenVerwerker/BuildInfo.properties ([18da36a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/18da36aebdeec700a121756b1e9142879b40e4de))


### 📝 Documentation

* update CONTRIBUTING.md ([11a3694](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/11a36948e0efeebdbed098699908f61abab6d6b4))

## [6.4.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.4.0...v6.4.1) (2023-07-03)


### 🐛 Bug Fixes

* add missing parameter ([efa742e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/efa742e7f54e51a0473ff8c57ba237eed5de9ef2))

## [6.4.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.3.5...v6.4.0) (2023-07-03)


### 🍕 Features

* add company registration to dispatcher ([d620003](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/d620003fd6f48b73d642284afcfea6dbf0237246))
* add first iteration opslaanInkNietNatuurlijkPersoon ([84b9861](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/84b98612436ce211f31bf1703816665d40daf1bf))


### 🐛 Bug Fixes

* incorrect xslt variable ([2a42f41](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2a42f418daf24e4d973c1cae5d622681c2f1863c))
* renaming issues ([66ae9db](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/66ae9dbafefebf2722ed0c9b34787ad082bae63a))


### 🧑‍💻 Code Refactoring

* rename pipe SetONum ([29a2b22](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/29a2b220c2d58478b6837e79dcd14a364bee04e7))

## [6.3.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.3.4...v6.3.5) (2023-07-02)


### 🐛 Bug Fixes

* Improve error handling ([#49](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/49)) ([1fd3381](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1fd338180bab1290a715b972c4159aa1244e2d6b))
* sync custom code with latest ff ([#50](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/50)) ([948a110](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/948a110bf47a84ff68a9479c7cd45042a195f9f4))

## [6.3.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.3.3...v6.3.4) (2023-06-30)


### 🐛 Bug Fixes

* incorrect input for XSLTPipes ([832ed1f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/832ed1f1a1c772010ef78001109c0081fdc94f78))

## [6.3.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.3.2...v6.3.3) (2023-06-30)


### 🧑‍💻 Code Refactoring

* change sessionkey type ([e9fc89b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e9fc89ba9985bd7d3460aa7ed9b22e007d901755))

## [6.3.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.3.1...v6.3.2) (2023-06-30)


### 🧑‍💻 Code Refactoring

* incorrect table name ([68096ea](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/68096ea7acd188c198cd89ec99b35bfb3f5e1fad))

## [6.3.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.3.0...v6.3.1) (2023-06-30)


### 🧑‍💻 Code Refactoring

* incorrect names and values ([5c9308e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/5c9308e3bf27b426f5119d0e9cbe88c43e4803c3))

## [6.3.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.14...v6.3.0) (2023-06-30)


### 🍕 Features

* re-use afzender & onderwerp ([6bb560e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/6bb560eae45d396c94f876bde76065ef5c0c20a0))

## [6.2.14](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.13...v6.2.14) (2023-06-29)


### 🐛 Bug Fixes

* add tcpKeepAlive to psql url ([915ea03](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/915ea03b887365d4f07ade8749b4c4df39a63cb2))

## [6.2.13](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.12...v6.2.13) (2023-06-29)


### 🐛 Bug Fixes

* add additional url parameters string to the psql resource ([4a40ebe](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4a40ebe503db5cfdcbff3e66fc39d00e7fc82839))

## [6.2.12](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.11...v6.2.12) (2023-06-28)


### 🐛 Bug Fixes

* restore Ladybug default values for truncating messages ([b0cbe6f](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b0cbe6ff72ec2d1f95ff0c7c513e42e65eac19c7))

## [6.2.11](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.10...v6.2.11) (2023-06-28)


### 🧑‍💻 Code Refactoring

* re-enable wrapper properly ([358d72a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/358d72a836547e5202e4d9a31c7a6d79491db731))

## [6.2.10](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.9...v6.2.10) (2023-06-28)


### 🧑‍💻 Code Refactoring

* deactivate wrapper ([9fc4501](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/9fc4501889fb89080b8f596f8b614da2fd45c164))

## [6.2.9](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.8...v6.2.9) (2023-06-28)


### 🐛 Bug Fixes

* adjust incorrect xpathexpression ([f4b38bb](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f4b38bbd9daa251567d1782804ac3652a072e0cf))

## [6.2.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.7...v6.2.8) (2023-06-28)


### 🐛 Bug Fixes

* enable XA ([f147d41](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f147d41924e37e6d46f19354c84a685454c3e02b))

## [6.2.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.6...v6.2.7) (2023-06-28)


### 🧑‍💻 Code Refactoring

* attempt to send correct message to corsa ([a1a9b61](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a1a9b61edc9607b6d99ffa23166eb1b700caba46))

## [6.2.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.5...v6.2.6) (2023-06-27)


### 🧑‍💻 Code Refactoring

* remove sender 6 and 7 validators ([28c8feb](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/28c8febbdcbbd6f7b189e2940ec4d1783574358f))

## [6.2.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.4...v6.2.5) (2023-06-27)


### 🧑‍💻 Code Refactoring

* add soapNamespace attribute ([8ba301b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8ba301b90261c0653c0109798594a7969ea5e72e))

## [6.2.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.3...v6.2.4) (2023-06-27)


### 🧑‍💻 Code Refactoring

* change vertrouwelijkheid_cache query ([c107277](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/c107277f3cc18204418e9c46c65fec1f9ef8559b))

## [6.2.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.2...v6.2.3) (2023-06-27)


### 🧑‍💻 Code Refactoring

* change CreateFileVersion XSLT ([0b2d785](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/0b2d785f49b1ac6a5dbb939aca566f7265dc72fc))

## [6.2.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.1...v6.2.2) (2023-06-26)


### 🤖 Build System

* try to fix it ([a17498b](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a17498b17b76ddd91b6af0b9fa5de701bd636209))

## [6.2.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.2.0...v6.2.1) (2023-06-26)


### 🤖 Build System

* try to fix it ([a7b8003](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a7b80034a834696d290a010c28445c9f1d3a1567))

## [6.2.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.8...v6.2.0) (2023-06-26)


### 🍕 Features

* make release for upload in HIP ([87f747a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/87f747a7b4f3234a8936976e4fea111ef46d0718))
* make release for upload in hit ([b3ffa29](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b3ffa2978917a7b4bfc44aca1e8e66981cfdd610))


### 🤖 Build System

* try to fix it ([40678a1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/40678a15d11c7d14431625ea4539861a13820faf))

## [6.1.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.7...v6.1.8) (2023-06-26)


### 🐛 Bug Fixes

* prevent unique primarykey error ([e17f58e](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/e17f58ec57f6516aa790f110b2c07d4f90bf9ebe))

## [6.1.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.6...v6.1.7) (2023-06-26)


### 🐛 Bug Fixes

* incorrect obtaining of afzender value ([#40](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/40)) ([b29080d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b29080d4825917c08417b5dcc3dda336f02e3952))
* replace incorrect xpath ([#41](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/41)) ([2f59a42](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/2f59a42cb6cdc4a789975df0a10850f010697b43))

## [6.1.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.5...v6.1.6) (2023-06-23)


### 🐛 Bug Fixes

* allow CreatePerson to be called ([4f78865](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/4f78865bac6c024d597cd687c2695745e7222c64))

## [6.1.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.4...v6.1.5) (2023-06-23)


### 🐛 Bug Fixes

* vertrouwelijkheid xpath error ([2757585](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/275758593bc64a9c22b0231b0fcc00cc8224131f))

## [6.1.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.3...v6.1.4) (2023-06-23)


### 🐛 Bug Fixes

* correct database typing ([71e80e8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/71e80e86c26d5b8b2a7e676351d9af91d7227d80))

## [6.1.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.2...v6.1.3) (2023-06-23)


### 🐛 Bug Fixes

* show version in console ([a16f2fa](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a16f2fa14d59dbccffcd3f32d37c1c82c90d8e1a))

## [6.1.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.1...v6.1.2) (2023-06-23)


### 🐛 Bug Fixes

* adjust incorrect DATETIME format ([113e141](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/113e1414e8f409f40d67f9074cf940a3a6446298))

## [6.1.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.1.0...v6.1.1) (2023-06-23)


### 🐛 Bug Fixes

* remove wrong datasource value ([1a6099d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/1a6099dafcee6f5fffabe93e8525a21117ac91d4))

## [6.1.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.0.2...v6.1.0) (2023-06-23)


### 🍕 Features

* implement vertrouwelijkheid cache ([#36](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/36)) ([8abedd8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/8abedd8f9552981b941b045c83fd9e355f78bb86))

## [6.0.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.0.1...v6.0.2) (2023-06-22)


### 🐛 Bug Fixes

* CONTRIBUTING.md links ([f028902](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f028902687f13043de050b30c13e409efd5c7a50))
* CONTRIBUTING.md links ([f704734](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f704734f5c1224f911b5bb9f948ae304fb6c2230))
* CONTRIBUTING.md links ([ad50835](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/ad5083594a4f4dab1a199889e7c90d7bc1a7a8ae))

## [6.0.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v6.0.0...v6.0.1) (2023-06-22)

## [6.0.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v5.0.0...v6.0.0) (2023-06-22)


### ⚠ BREAKING CHANGES

* This is what breaks

### chore

* example of a chore that breaks ([9b1bb23](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/9b1bb23b8f145f3cf0394e5f70efc7bc9a6b81b6))

## [5.0.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v4.0.0...v5.0.0) (2023-06-22)


### ⚠ BREAKING CHANGES

* This breaks

Additional information about the breaking change

### chore

* the first chore ([12928e4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/12928e4d896acb740b6eb762d515761067e94544))

## [4.0.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v3.0.0...v4.0.0) (2023-06-22)


### ⚠ BREAKING CHANGES

* This is what breaks

chore: We have some other chore

### chore

* testing a realistic breaking change ([23478ec](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/23478ec363e8d3484fa1e6bd2d57966b637ee153))

## [3.0.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.8...v3.0.0) (2023-06-22)


### ⚠ BREAKING CHANGES

* the footer

### chore

* test breaking change ([994b9f3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/994b9f396a39d89f4affcda8595b69c97d20f66d))

## [2.2.8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.7...v2.2.8) (2023-06-22)

## [2.2.7](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.6...v2.2.7) (2023-06-22)

## [2.2.6](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.5...v2.2.6) (2023-06-21)


### 🐛 Bug Fixes

* BuildInfo.properties ([b87d8a2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/b87d8a273b5b97e1c20706f64a4fb18133440147))

## [2.2.5](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.4...v2.2.5) (2023-06-21)


### 🐛 Bug Fixes

* write BuildInfo.properties in time ([a85d84a](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a85d84ad1a247fda66e7ecbe233140bd7f6e0ac9))

## [2.2.4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.3...v2.2.4) (2023-06-21)


### 🐛 Bug Fixes

* try to write BuildInfo.properties ([1659673](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/16596739c8dcbd707fd94730404ae838c052288b))



Writing BuildInfo.properties

## [2.2.3](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.2...v2.2.3) (2023-06-21)


### 🐛 Bug Fixes

* try to write BuildInfo.properties ([741b1f8](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/741b1f80effdb0b9fb16d7dfd8a5e5e837330e65))

## [2.2.2](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.1...v2.2.2) (2023-06-21)


### 🐛 Bug Fixes

* try to write BuildInfo.properties ([75f78a4](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/75f78a459a689538af87fab85862294d2a0a28aa))

## [2.2.1](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.2.0...v2.2.1) (2023-06-21)


### 🐛 Bug Fixes

* show when BuildInfo.properties is about to be updated ([74ad906](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/74ad9064ccbf442d150201d3cc57408e92aa1b17))

## [2.2.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.1.0...v2.2.0) (2023-06-20)


### 🍕 Features

* decode incoming base64 ([#26](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/26)) ([f6d7284](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f6d7284456e240896f14c4c7683e60e85c165df5))


### 🐛 Bug Fixes

* add the deployment to the code ([#25](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/25)) ([f34cbdb](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/f34cbdbb6fe5992450c1086b423d26fca2b28173))
* layer order in Dockerfile ([#28](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/issues/28)) ([a107b53](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/a107b531fff87ad56119cfea8635488acc64bddf))

## [2.1.0](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/compare/v2.0.0...v2.1.0) (2023-06-16)


### 🍕 Features

* Remove dummy comment that was added in 2.0.0 ([cce920d](https://github.com/Sudwest-Fryslan/WebformulierenVerwerker/commit/cce920d3ec2a3a3924d2c748ebfefe08c0223936))
