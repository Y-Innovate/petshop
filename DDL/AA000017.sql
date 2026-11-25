-- Add CHILDFRIENDLY column to animals table in petstore database.
-- Y = the animal is child friendly, N = it is not.
-- Existing rows get the default N. Run after AA000009.

-- Set SQLID
   SET CURRENT SQLID='{{SQLID}}';

-- Add CHILDFRIENDLY column
   ALTER TABLE {{SCHEMA}}.{{ANIMALS_TBNAME}}
     ADD COLUMN CHILDFRIENDLY GRAPHIC(1) NOT NULL WITH DEFAULT 'N';

   COMMIT;