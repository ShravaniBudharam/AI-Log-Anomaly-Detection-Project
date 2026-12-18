#!/bin/bash
for i in {1..567}
do
	curl -s -o /dev/null http://localhost/randompage
done
