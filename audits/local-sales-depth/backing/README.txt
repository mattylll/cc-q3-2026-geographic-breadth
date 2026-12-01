Development Finance: Check Flat-Sales Evidence Before Setting Your Exit Value
Matt Lenzie / Construction Capital, prepared 30 November 2026.
Supporting analytical adaptation CC-DF-2026Q3-A13, not a new independent study.

This audit uses the earlier fixed 5 October 2026 source edition, not a November refresh. Latest transaction date 28 August 2026; no September records. Retained sales are provisional registrations and not full-quarter activity, stock, demand, absorption, valuation comparables or lender requirements.

Files: district-inputs.json preserves all335 district labels and original D/S/T/F mappings for Q3. district-count-audit.csv has335rows. property-type-summary.csv has4rows. flag-sensitivity.csv has12rows. thin-flat-examples.csv has8rows, ordered by descending all-type count then alphabetically. results.json, data-dictionary.txt, source-manifest.json, reproduce.py and LICENSE.txt document the method.

Run Python3.9+ reproduce.py with no extra packages. Outputs are written beside the script. Reconciles all335district totals to61717 and checks each sum of explicit property-type counts. Code independently counts and exports denominators and flags. Missing keys remain blank in CSV with presence flags. No imputation. Source has18explicit zero all-type labels. Historical labels have not been harmonised to current boundaries.

The default20-record and100-all-type cutoffs are transparent descriptive choices, not a pass/fail standard. Sensitivity cutoffs10,20,50 are exclusive and count only positive values. Counts do not establish suitable comparables, statistical reliability, finance availability or final quarterly activity. Original Q3 reports retain their own IDs and rights.
