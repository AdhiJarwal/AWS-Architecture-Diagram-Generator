#!/usr/bin/env python3
"""
Working draw.io integration that properly opens diagrams
"""
import sys
import base64
import urllib.parse

def create_drawio_url(prompt):
    """Create working draw.io URL"""
    
    # Create minimal but working XML
    xml_content = create_working_xml(prompt)
    
    # Encode properly
    encoded_xml = base64.b64encode(xml_content.encode('utf-8')).decode('utf-8')
    
    # Create URL with correct parameters
    url = f"https://app.diagrams.net/?libs=aws4&xml={encoded_xml}"
    
    return url

def create_working_xml(prompt):
    """Create working draw.io XML"""
    
    arch_type = detect_architecture_type(prompt)
    
    # Base XML structure that works
    xml = '''<mxfile host="app.diagrams.net" modified="2024-01-01T00:00:00.000Z" agent="AWS Architecture Generator" version="22.1.11" etag="generated" type="device">
  <diagram name="AWS Architecture" id="aws-diagram">
    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>'''
    
    # Add services based on architecture type
    if arch_type == 'serverless':
        xml += '''
        <mxCell id="2" value="CloudFront" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.cloudfront;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="100" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="3" value="S3" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.s3;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="250" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="4" value="API Gateway" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.api_gateway;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="400" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="5" value="Lambda" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.lambda;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="550" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="6" value="DynamoDB" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.dynamodb;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="400" y="250" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="7" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="2" target="3">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="8" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="3" target="4">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="9" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="4" target="5">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="10" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="5" target="6">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>'''
    
    elif arch_type == 'microservices':
        xml += '''
        <mxCell id="2" value="ALB" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.application_load_balancer;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="100" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="3" value="Fargate 1" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.fargate;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="250" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="4" value="Fargate 2" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.fargate;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="400" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="5" value="RDS" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.rds;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="250" y="250" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="6" value="DynamoDB" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.dynamodb;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="400" y="250" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="7" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="2" target="3">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="8" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="2" target="4">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="9" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="3" target="5">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="10" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="4" target="6">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>'''
    
    else:  # Default web app
        xml += '''
        <mxCell id="2" value="CloudFront" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.cloudfront;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="100" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="3" value="ALB" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.application_load_balancer;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="250" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="4" value="EC2" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.ec2;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="400" y="100" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="5" value="RDS" style="outlineConnect=0;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;shape=mxgraph.aws4.rds;fillColor=#F58534;fontColor=#ffffff;strokeColor=#ffffff;" vertex="1" parent="1">
          <mxGeometry x="400" y="250" width="60" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="6" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="2" target="3">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="7" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="3" target="4">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
        <mxCell id="8" value="" style="endArrow=classic;html=1;rounded=0;" edge="1" parent="1" source="4" target="5">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>'''
    
    xml += '''
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>'''
    
    return xml

def detect_architecture_type(prompt):
    """Detect architecture type"""
    p = prompt.lower()
    
    if any(x in p for x in ['serverless', 'lambda']):
        return 'serverless'
    elif any(x in p for x in ['microservice', 'container', 'fargate']):
        return 'microservices'
    else:
        return 'web_app'

def main():
    if len(sys.argv) < 2:
        print("Usage: python working_drawio_integration.py 'your prompt'")
        sys.exit(1)
    
    prompt = " ".join(sys.argv[1:])
    url = create_drawio_url(prompt)
    print(url)

if __name__ == "__main__":
    main()