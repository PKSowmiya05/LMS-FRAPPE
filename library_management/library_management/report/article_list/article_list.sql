SELECT
    article_name AS "Article Name:Data:250",
    author AS "Author:Data:200",
    category AS "Category:Data:150",
    isbn AS "ISBN:Data:150",
    
FROM tabArticle
WHERE
    status = 'Available'
    
ORDER BY article_name
