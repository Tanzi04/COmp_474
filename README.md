as demanded by the teaching assistant , ttl files have been created , compiled and all working 

sparql files are working and extract the 13 questions as per requirement.

There are multiple files which are involved in this code base

Files Extracted
PopulationOfBase
Sample Courses
TTL File Folder
questions 

There are assitional query txt and csv files which are loose and they are used just to diplay how the query statements are made and tested

A lot of these additional files were hardcoded and they were used as testing for multiple queries.

NOTE: Any python file that is not bounded by a folder is old code which did not fit our needs, it was scraped. Some of it was left laying around because some 
of the research that the team had done on some implementations could be reused later on the main code


Moving on the folders:


------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
TTL File Folder holds all relevant TTL Files that we have defined.
There's a few query files that aren't particularly interesting

The main focus on this folder lies on vocabulary_updated.ttl. the recent is dataset_1.ttl
This was a hardcoded vocabulary which we used to try and encapsulate the relevant properties and classes for the vocabulary
This file is called by a parser

This is the basis of 'extracted_courses.ttl'

'extracted_courses.ttl' is the creation of a parser, which is called from PopulationOfBase (Extract_Course_Data.py) which attempts to map the vocabulary with the merged course csv file.

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Files Extracted 

simply holds all the relevant csv files for the course population

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
PopulationOfBase

Holds all of the relevant parsers.

Note: That Extract_student_Data likely has an issue with the formating of the custom-made Sample Student data csv which we made in order to display how a student should be defined in the vocabulary

Course_Class is no longer relevant as we decided to not carry all the information to list, but rather directly send everything from csv to ttl

Extract Course Data has been discussed. It is a parser that tries to call the relevant ttl and csv files and attempts to merge the syntax to build the main database

Merge_Course_Csv takes the two concordia csv files which hold all relevant info and merges them into one file for an easy extraction

test.py was used as a test to try and figure out how python was reading the csv file 

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Sample Courses

As per the intructions of the outline, it holds all the relevant files for a class which would be needed to eventually map the large vocabulary for lecture and course content

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Sample Student Data 

holds the (apparently) badly formatted csv files. I've done so many iterations of this file 
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
