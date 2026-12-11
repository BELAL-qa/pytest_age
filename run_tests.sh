#!/bin/bash 
log_file="test_results_$(date +%Y_%m_%d).log"
pytest>"$log_file"
if grep -q "FAILED" "$log_file" ; then
echo "There is a failed test there : "
else
echo "every test went right !"
fi 